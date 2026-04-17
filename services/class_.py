from repositories.class_ import (
    get_class_by_id,
    get_classes,
    create_class,
    update_class_info,
    delete_class
)
from models.teacher import Teacher
from models.class_ import ClassInfo
from schemas.class_ import ClassCreate
from datetime import date
from typing import Optional, Dict, Any


def get_class_service(db, skip: int, limit: int, filters: Optional[Dict[str, Any]] = None):
    try:
        ls = get_classes(db, skip, limit, filters)
        page = skip // limit + 1
        page_size = limit
        if ls and len(ls) > 0:
            return {
                "message": "查询成功",
                "code": 200,
                "data": ls,
                "page": page,
                "page_size": page_size
            }
        else:
            return {
                "message": "无数据",
                "code": 404,
                "data": [],
                "page": 0,
                "page_size": 0
            }
    except Exception as e:
        db.rollback()
        return {
            "message": f"查询失败：{str(e)}",
            "code": 500,
            "data": [],
            "page": 0,
            "page_size": 0
        }


def create_class_service(db, class_info: ClassCreate):
    try:
        result1 = db.query(Teacher.position).filter(Teacher.teacher_id == class_info.head_teacher_id).first()
        result2 = db.query(Teacher.position).filter(Teacher.teacher_id == class_info.teacher_id).first()
        result3 = db.query(ClassInfo.class_name).filter(ClassInfo.class_name == class_info.class_name).first()

        if not (result1 and result1[0] == '班主任') or not (result2 and result2[0] == '授课老师'):
            return {"Code": 400, 'message': '老师的身份不符，请重新调配'}

        if result3 and result3[0] == class_info.class_name:
            return {"Code": 400, 'message': '班级已存在'}

        class_data = {
            'class_name': class_info.class_name,
            'start_time': class_info.start_time,
            'head_teacher_id': class_info.head_teacher_id or None,
            'teacher_id': class_info.teacher_id or None
        }

        res = create_class(db, class_data)
        return {
            "code": 200,
            "message": "创建班级成功",
            "data": res
        }
    except Exception as e:
        db.rollback()
        return {
            "code": 500,
            "message": f"创建失败",
            "data": []
        }


def get_class_by_id_service(db, class_id: int):
    data = get_class_by_id(db, class_id)
    if not data:
        return {
            "code": 404,
            "message": "班级不存在",
            "data": []
        }
    return {
        "code": 200,
        "message": "查询成功",
        "data": data
    }


def update_class_service(
    db,
    class_id: int,
    class_name: Optional[str] = None,
    start_time: Optional[date] = None,
    head_teacher_id: Optional[int] = None,
    teacher_id: Optional[int] = None
):
    try:
        current_class = get_class_by_id(db, class_id)
        if not current_class:
            return {
                "code": 404,
                "message": "班级不存在",
                "data": []
            }

        if class_name:
            result = db.query(ClassInfo.class_name).filter(ClassInfo.class_name == class_name).first()
            if result and result[0] == class_name:
                return {"Code": 400, "message": "班级重复"}

        if head_teacher_id is not None and head_teacher_id != 0:
            teacher = db.query(Teacher).filter(Teacher.teacher_id == head_teacher_id).first()
            if not teacher:
                return {"code": 400, "message": "班主任ID不存在", "data": None}
            if teacher.position != "班主任":
                return {"code": 400, "message": "老师身份不符，请重新调配", "data": None}

        if teacher_id is not None and teacher_id != 0:
            teacher = db.query(Teacher).filter(Teacher.teacher_id == teacher_id).first()
            if not teacher:
                return {"code": 400, "message": "授课老师ID不存在", "data": None}
            if teacher.position != "授课老师":
                return {"code": 400, "message": "老师身份不符，请重新调配", "data": None}

        update_data = {
            'class_name': class_name,
            'start_time': start_time,
            'head_teacher_id': head_teacher_id,
            'teacher_id': teacher_id
        }

        updated_class = update_class_info(db, class_id, update_data)
        return {
            "code": 200,
            "message": "更新班级成功",
            "data": updated_class
        }
    except Exception as e:
        print(f'错误{e}')
        db.rollback()
        return {
            "code": 500,
            "message": f"更新失败",
            "data": []
        }


def delete_class_service(db, class_id: int):
    try:
        deleted_class = delete_class(db, class_id)
        if not deleted_class:
            return {
                "code": 404,
                "message": "班级不存在或已被删除",
                "data": []
            }

        return {
            "code": 200,
            "message": "删除班级成功",
            "data": deleted_class
        }
    except Exception as e:
        db.rollback()
        return {
            "code": 500,
            "message": f"删除失败：{str(e)}",
            "data": []
        }
