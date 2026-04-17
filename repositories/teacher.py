from models.teacher import Teacher
from models.class_ import ClassInfo
from sqlalchemy.orm import Session
from sqlalchemy import and_
from models.student import Student
from typing import Optional, Dict, Any


def check_teacher_exists(db: Session, teacher_id: int):
    return db.query(Teacher).filter(
        Teacher.teacher_id == teacher_id,
        Teacher.is_deleted == 0
    ).first()


def check_phone_exists(db: Session, phone: str, exclude_teacher_id: Optional[int] = None):
    query = db.query(Teacher).filter(
        Teacher.phone == phone,
        Teacher.is_deleted == 0
    )
    if exclude_teacher_id:
        query = query.filter(Teacher.teacher_id != exclude_teacher_id)
    return query.first()


def check_bound_as_teacher(db: Session, teacher_id: int):
    return db.query(ClassInfo).filter(
        ClassInfo.teacher_id == teacher_id,
        ClassInfo.is_deleted == 0
    ).first()


def check_bound_as_head_teacher(db: Session, teacher_id: int):
    return db.query(ClassInfo).filter(
        ClassInfo.head_teacher_id == teacher_id,
        ClassInfo.is_deleted == 0
    ).first()


def check_bound_as_advisor(db: Session, teacher_id: int):
    return db.query(Student).filter(
        Student.advisor_id == teacher_id,
        Student.is_deleted == 0
    ).first()


def get_teachers(db: Session, phone_search: str, gender_search: str, position_search: str, name_search: str, page: int, size: int):
    conditions = [Teacher.is_deleted == 0]
    if name_search:
        conditions.append(Teacher.name.contains(name_search))
    if phone_search and phone_search == 'del':
        conditions.append(Teacher.phone.is_(None))
    elif phone_search:
        conditions.append(Teacher.phone.contains(phone_search))
    if gender_search and gender_search == 'del':
        conditions.append(Teacher.gender.is_(None))
    elif gender_search:
        conditions.append(Teacher.gender == gender_search)
    if position_search and position_search == 'del':
        conditions.append(Teacher.position.is_(None))
    elif position_search:
        conditions.append(Teacher.position.contains(position_search))

    query = db.query(Teacher)
    if conditions:
        query = query.filter(and_(*conditions))

    return query.offset((page - 1) * size).limit(size).all()


def create_teacher(db: Session, teacher_data: Dict[str, Any]):
    new_teacher = Teacher(**teacher_data)
    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)
    return new_teacher


def get_teacher_by_id(db: Session, teacher_id: int):
    return db.query(Teacher).filter(Teacher.teacher_id == teacher_id).first()


def get_teacher_classes_as_teacher(db: Session, teacher_id: int):
    return db.query(ClassInfo).filter(ClassInfo.teacher_id == teacher_id).all()


def get_teacher_classes_as_head_teacher(db: Session, teacher_id: int):
    return db.query(ClassInfo).filter(ClassInfo.head_teacher_id == teacher_id).all()


def update_teacher(db: Session, teacher_id: int, update_data: Dict[str, Any]):
    teacher_data = db.query(Teacher).filter(Teacher.teacher_id == teacher_id).first()
    if not teacher_data:
        return None

    for key, value in update_data.items():
        setattr(teacher_data, key, value)

    db.commit()
    db.refresh(teacher_data)
    return teacher_data


def delete_teacher(db: Session, teacher_id: int):
    teacher_data = db.query(Teacher).filter(Teacher.teacher_id == teacher_id).first()
    if not teacher_data or teacher_data.is_deleted == 1:
        return None
    teacher_data.is_deleted = 1
    db.commit()
    db.refresh(teacher_data)
    return teacher_data
