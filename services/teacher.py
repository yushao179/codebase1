from repositories.teacher import (
    check_teacher_exists,
    check_phone_exists,
    check_bound_as_teacher,
    check_bound_as_head_teacher,
    check_bound_as_advisor,
    get_teachers,
    create_teacher,
    get_teacher_by_id,
    get_teacher_classes_as_teacher,
    get_teacher_classes_as_head_teacher,
    update_teacher,
    delete_teacher
)
from schemas.teacher import TeacherResponse, TeacherListResponse, CreateRes, TeacherListItem
from fastapi import HTTPException
from typing import Optional, Dict, Any


def get_teachers_service(db, phone_search: str, gender_search: str, position_search: str, name_search: str, page: int, size: int):
    try:
        teachers_list = get_teachers(db, phone_search, gender_search, position_search, name_search, page, size)
        if teachers_list:
            return TeacherListResponse(
                message="响应成功",
                code=200,
                data=[
                    TeacherListItem(
                        teacher_id=t.teacher_id,
                        name=t.name,
                        gender=t.gender,
                        phone=t.phone,
                        position=t.position
                    )
                    for t in teachers_list
                ]
            )
        else:
            return TeacherListResponse(message="无数据", code=404, data=None)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()


def create_teacher_service(db, name: str, gender: Optional[str] = None, phone: Optional[str] = None, position: Optional[str] = None):
    if phone == '':
        phone = None
    if gender == '':
        gender = None
    if position == '':
        position = None

    try:
        if phone and check_phone_exists(db, phone):
            raise HTTPException(status_code=400, detail=f'手机号 {phone} 已存在')

        teacher_data = {
            'name': name,
            'gender': gender,
            'phone': phone,
            'position': position
        }

        new_teacher = create_teacher(db, teacher_data)

        return CreateRes(
            message="创建成功",
            code=200,
            data=TeacherResponse(
                teacher_id=new_teacher.teacher_id,
                name=new_teacher.name,
                gender=new_teacher.gender,
                phone=new_teacher.phone,
                position=new_teacher.position
            )
        )
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()


def update_teacher_service(db, teacher_id: int, name: str = '', gender: str = '', phone: str = '', position: str = ''):
    if phone == '':
        phone = None
    if gender == '':
        gender = None
    if position == '':
        position = None

    try:
        existing_teacher = check_teacher_exists(db, teacher_id)
        if not existing_teacher:
            raise HTTPException(status_code=404, detail=f'id {teacher_id} 不存在')

        newupdate = {}

        if name and name != existing_teacher.name:
            newupdate['name'] = name
        if gender and gender != existing_teacher.gender:
            if gender == 'del':
                gender = None
            newupdate['gender'] = gender
        if phone and phone != existing_teacher.phone:
            existing_phone = check_phone_exists(db, phone)
            if existing_phone:
                raise HTTPException(status_code=400, detail=f'手机号 {phone} 已被占用，请重试')
            if phone == 'del':
                phone = None
            newupdate['phone'] = phone
        if position and position != existing_teacher.position:
            as_teacher = check_bound_as_teacher(db, teacher_id)
            if as_teacher:
                raise HTTPException(status_code=400, detail=f'教师 {teacher_id} 已经绑定班级（授课老师），无法修改职位')
            as_head_teacher = check_bound_as_head_teacher(db, teacher_id)
            if as_head_teacher:
                raise HTTPException(status_code=400, detail=f'教师 {teacher_id} 已经绑定班级（班主任），无法修改职位')
            as_advisor = check_bound_as_advisor(db, teacher_id)
            if as_advisor:
                raise HTTPException(status_code=400, detail=f'教师 {teacher_id} 已经绑定学生（咨询顾问），无法修改职位')
            if position == 'del':
                position = None
            newupdate['position'] = position

        if not newupdate:
            return CreateRes(
                message="没有需要更新的字段",
                code=200,
                data=TeacherResponse(
                    teacher_id=existing_teacher.teacher_id,
                    name=existing_teacher.name,
                    gender=existing_teacher.gender,
                    phone=existing_teacher.phone,
                    position=existing_teacher.position
                )
            )

        updated_teacher = update_teacher(db, teacher_id, newupdate)

        if not updated_teacher:
            raise HTTPException(status_code=404, detail=f'教师 {teacher_id} 更新失败')

        return CreateRes(
            message="更新成功",
            code=200,
            data=TeacherResponse(
                teacher_id=updated_teacher.teacher_id,
                name=updated_teacher.name,
                gender=updated_teacher.gender,
                phone=updated_teacher.phone,
                position=updated_teacher.position
            )
        )
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f'更新失败：{str(e)}')
    finally:
        db.close()


def get_teacher_by_id_service(db, teacher_id: int):
    try:
        teacher = get_teacher_by_id(db, teacher_id)
        if not teacher or teacher.is_deleted == 1:
            return []
        res = []
        if teacher.position == '咨询顾问':
            res.append({
                'teacher_id': teacher.teacher_id,
                'name': teacher.name,
                'gender': teacher.gender,
                'phone': teacher.phone,
                'position': teacher.position,
                'class_info': []
            })
        elif teacher.position == '授课老师':
            teacher_class = get_teacher_classes_as_teacher(db, teacher_id)
            res.append({
                'teacher_id': teacher.teacher_id,
                'name': teacher.name,
                'gender': teacher.gender,
                'phone': teacher.phone,
                'position': teacher.position,
                'class_info': [{
                    'class_id': cls.class_id,
                    'class_name': cls.class_name,
                    'class_time': cls.start_time
                } for cls in teacher_class]
            })
        elif teacher.position == '班主任':
            teacher_class = get_teacher_classes_as_head_teacher(db, teacher_id)
            res.append({
                'teacher_id': teacher.teacher_id,
                'name': teacher.name,
                'gender': teacher.gender,
                'phone': teacher.phone,
                'position': teacher.position,
                'class_info': [{
                    'class_id': cls.class_id,
                    'class_name': cls.class_name,
                    'class_time': cls.start_time
                } for cls in teacher_class]
            })
        return res
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'查询失败: {str(e)}')
    finally:
        db.close()


def delete_teacher_service(db, teacher_id: int):
    try:
        existing_teacher = check_teacher_exists(db, teacher_id)
        if not existing_teacher:
            raise HTTPException(status_code=404, detail=f'id {teacher_id} 不存在')

        as_teacher = check_bound_as_teacher(db, teacher_id)
        if as_teacher:
            raise HTTPException(status_code=400, detail=f'教师 {teacher_id} 已经绑定班级，请勿删除')

        as_head_teacher = check_bound_as_head_teacher(db, teacher_id)
        if as_head_teacher:
            raise HTTPException(status_code=400, detail=f'教师 {teacher_id} 已经绑定班级，请勿删除')

        as_advisor = check_bound_as_advisor(db, teacher_id)
        if as_advisor:
            raise HTTPException(status_code=400, detail=f'教师 {teacher_id} 已经绑定学生，请勿删除')

        deleted_teacher = delete_teacher(db, teacher_id)
        if deleted_teacher:
            return {
                "teacher_id": deleted_teacher.teacher_id,
                "name": deleted_teacher.name,
                "gender": deleted_teacher.gender,
                "phone": deleted_teacher.phone,
                "position": deleted_teacher.position
            }
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f'删除失败: {str(e)}')
    finally:
        db.close()
