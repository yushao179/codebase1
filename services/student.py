from repositories.student import (
    get_student_by_id,
    create_student,
    update_student,
    delete_student,
    query_students
)
from datetime import datetime
from typing import Optional


def clean_time_value(value):
    if value in ("string", "0", ""):
        return None
    return value


def parse_datetime(value):
    if not value:
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        try:
            return datetime.strptime(value, "%Y-%m-%d")
        except ValueError:
            return None


def get_student_info_service(db, stu_id: int):
    result = get_student_by_id(db, stu_id)
    if result:
        return result
    else:
        return "未能找到相关信息"


def add_student_service(
    db,
    class_id: int,
    name: str,
    origin: Optional[str] = '',
    graduate_school: Optional[str] = '',
    major: Optional[str] = '',
    enroll_time: Optional[str] = None,
    graduate_time: Optional[str] = None,
    education: Optional[str] = '',
    advisor_id: Optional[int] = None,
    age: Optional[int] = None,
    gender: Optional[str] = None
):
    try:
        enroll_time_clean = clean_time_value(enroll_time)
        graduate_time_clean = clean_time_value(graduate_time)

        student_data = {
            'class_id': class_id,
            'name': name,
            'origin': origin or None,
            'graduate_school': graduate_school or None,
            'major': major or None,
            'enroll_time': parse_datetime(enroll_time_clean),
            'graduate_time': parse_datetime(graduate_time_clean),
            'education': education or None,
            'advisor_id': advisor_id,
            'age': age,
            'gender': gender or None,
            'is_deleted': 0
        }

        new_stu = create_student(db, student_data)

        return {
            "Code": 200,
            "message": "添加成功",
            "stu_id": new_stu.stu_id
        }

    except Exception as e:
        print(e)
        db.rollback()
        return {
            "Code": 400,
            "message": "添加失败",
            "stu_id": None
        }


def update_student_service(
    db,
    stu_id: int,
    class_id: Optional[int] = None,
    name: Optional[str] = '',
    origin: Optional[str] = '',
    graduate_school: Optional[str] = '',
    major: Optional[str] = '',
    enroll_time: Optional[str] = '',
    graduate_time: Optional[str] = '',
    education: Optional[str] = '',
    advisor_id: Optional[int] = None,
    age: Optional[int] = None,
    gender: Optional[str] = ''
):
    try:
        enroll_time_clean = clean_time_value(enroll_time)
        graduate_time_clean = clean_time_value(graduate_time)

        update_data = {
            "class_id": class_id,
            "name": name,
            "origin": origin,
            "graduate_school": graduate_school,
            "major": major,
            "enroll_time": parse_datetime(enroll_time_clean),
            "graduate_time": parse_datetime(graduate_time_clean),
            "education": education,
            "advisor_id": advisor_id,
            "age": age,
            "gender": gender
        }

        result = update_student(db, stu_id, update_data)

        if not result:
            return {"Code": 400, "message": "学生不存在"}

        return {"Code": 200, "message": "信息变更完成", "data": result}

    except Exception as e:
        print(f'错误{e}')
        db.rollback()
        raise


def delete_student_service(db, stu_id: int):
    try:
        result = delete_student(db, stu_id)
        if result:
            return {"Code": 200, "message": "信息删除成功"}
        else:
            return {"Code": 400, "message": "信息删除失败"}
    except Exception:
        return {"Code": 400, "message": "信息删除失败"}


def query_students_service(
    db,
    stu_id: Optional[int] = None,
    class_id: Optional[int] = None,
    name: Optional[str] = '',
    origin: Optional[str] = '',
    graduate_school: Optional[str] = '',
    major: Optional[str] = '',
    enroll_time: Optional[str] = '',
    graduate_time: Optional[str] = '',
    education: Optional[str] = '',
    advisor_id: Optional[int] = None,
    max_age: int = 120,
    min_age: int = 0,
    gender: Optional[str] = '',
    is_deleted: int = 0,
    page: int = 1,
    limit: int = 10
):
    try:
        filters = {
            'stu_id': stu_id,
            'class_id': class_id,
            'name': name,
            'origin': origin,
            'graduate_school': graduate_school,
            'major': major,
            'enroll_time': clean_time_value(enroll_time),
            'graduate_time': clean_time_value(graduate_time),
            'education': education,
            'advisor_id': advisor_id,
            'max_age': max_age,
            'min_age': min_age,
            'gender': gender,
            'is_deleted': is_deleted,
            'page': page,
            'limit': limit
        }

        result = query_students(db, filters)

        if result:
            return {"Code": 200, "message": "已找到学员信息", "total-value": len(result), "如下": result}
        else:
            return {"Code": 200, "message": "未找到符合条件的学员信息", "total-value": 0, "如下": []}
    except Exception as e:
        print(e)
        return {"Code": 400, "message": "搜索过程中出现错误，请重试"}
