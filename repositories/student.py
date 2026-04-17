from models.student import Student
from sqlalchemy import and_
from typing import Optional, Dict, Any


def get_student_by_id(db, stu_id: int):
    return db.query(Student).filter(
        and_(Student.stu_id == stu_id, Student.is_deleted == 0)
    ).first()


def create_student(db, student_data: Dict[str, Any]):
    new_stu = Student(**student_data)
    db.add(new_stu)
    db.commit()
    db.refresh(new_stu)
    return new_stu


def update_student(db, stu_id: int, update_data: Dict[str, Any]):
    result = db.query(Student).filter(
        and_(Student.stu_id == stu_id, Student.is_deleted == 0)
    ).first()
    if result:
        for key, value in update_data.items():
            if value is not None and value != "" and value != 0:
                setattr(result, key, value)
        db.commit()
        db.refresh(result)
    return result


def delete_student(db, stu_id: int):
    result = db.query(Student).filter(
        and_(Student.stu_id == stu_id, Student.is_deleted == 0)
    ).first()
    if result:
        result.is_deleted = 1
        db.commit()
    return result


def query_students(db, filters: Dict[str, Any]):
    is_deleted = filters.get('is_deleted', 0)
    if is_deleted == 0 or is_deleted is None:
        query = db.query(Student).filter(Student.is_deleted == 0)
    elif is_deleted == 1:
        query = db.query(Student).filter(Student.is_deleted == 1)
    else:
        return []

    if filters.get('stu_id'):
        query = query.filter(Student.stu_id == filters['stu_id'])
    if filters.get('class_id'):
        query = query.filter(Student.class_id == filters['class_id'])
    if filters.get('name'):
        query = query.filter(Student.name.like(f"%{filters['name']}%"))
    if filters.get('origin'):
        query = query.filter(Student.origin.like(f"%{filters['origin']}%"))
    if filters.get('major'):
        query = query.filter(Student.major == filters['major'])
    if filters.get('graduate_school'):
        query = query.filter(Student.graduate_school.like(f"%{filters['graduate_school']}%"))
    if filters.get('education'):
        query = query.filter(Student.education == filters['education'])
    if filters.get('advisor_id'):
        query = query.filter(Student.advisor_id == filters['advisor_id'])
    if filters.get('gender'):
        query = query.filter(Student.gender == filters['gender'])
    if filters.get('max_age'):
        query = query.filter(Student.age <= filters['max_age'])
    if filters.get('min_age'):
        query = query.filter(Student.age >= filters['min_age'])

    page = filters.get('page', 1)
    limit = filters.get('limit', 10)
    return query.offset((page - 1) * limit).limit(limit).all()
