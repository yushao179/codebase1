from sqlalchemy.orm import Session
from models.class_ import ClassInfo
from datetime import date
from typing import Optional, Dict, Any


def get_class_by_id(db: Session, class_id: int):
    return db.query(ClassInfo).filter(
        ClassInfo.class_id == class_id,
        ClassInfo.is_deleted == 0
    ).first()


def get_classes(db: Session, skip: int, limit: int, filters: Optional[Dict[str, Any]] = None):
    query = db.query(ClassInfo).filter(ClassInfo.is_deleted == 0)

    if filters:
        if filters.get('class_name'):
            query = query.filter(ClassInfo.class_name.like(f"%{filters['class_name']}%"))
        if filters.get('head_teacher_id'):
            query = query.filter(ClassInfo.head_teacher_id == filters['head_teacher_id'])
        if filters.get('teacher_id'):
            query = query.filter(ClassInfo.teacher_id == filters['teacher_id'])
        if filters.get('start_time'):
            query = query.filter(ClassInfo.start_time == filters['start_time'])

    return query.offset(skip).limit(limit).all()


def create_class(db: Session, class_data: Dict[str, Any]):
    db_class = ClassInfo(**class_data)
    db.add(db_class)
    db.commit()
    db.refresh(db_class)
    return db_class


def update_class_info(
    db: Session,
    class_id: int,
    update_data: Dict[str, Any]
):
    db_class = db.query(ClassInfo).filter(ClassInfo.class_id == class_id).first()

    if not db_class:
        return None

    for key, value in update_data.items():
        if value is not None and value != "" and value != 0:
            if key == 'head_teacher_id' and value == 0:
                setattr(db_class, key, None)
            elif key == 'teacher_id' and value == 0:
                setattr(db_class, key, None)
            else:
                setattr(db_class, key, value)

    db.commit()
    db.refresh(db_class)
    return db_class


def delete_class(db: Session, class_id: int):
    db_class = db.query(ClassInfo).filter(
        ClassInfo.class_id == class_id,
        ClassInfo.is_deleted == 0
    ).first()

    if not db_class:
        return None

    db_class.is_deleted = 1
    db.commit()
    db.refresh(db_class)
    return db_class
