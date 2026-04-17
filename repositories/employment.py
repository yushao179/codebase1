from sqlalchemy.orm import Session
from models.employment import Employment
from models.student import Student
from models.class_ import ClassInfo
from typing import Optional, Dict, Any


def get_employment_query(db: Session):
    return db.query(Employment).outerjoin(Student, Employment.stu_id == Student.stu_id).outerjoin(
        ClassInfo, Student.class_id == ClassInfo.class_id
    ).add_columns(
        Student.name.label("stu_name"),
        ClassInfo.class_id.label("class_id"),
        ClassInfo.class_name.label("class_name")
    )


def get_employment_data(db: Session, stu_id: Optional[int] = None, name: Optional[str] = None,
                        company: Optional[str] = None, salary: Optional[float] = None,
                        class_id: Optional[int] = None, class_name: Optional[str] = None):
    query = get_employment_query(db)
    query = query.filter(Employment.is_deleted == 0)

    if class_id:
        query = query.filter(ClassInfo.class_id == class_id)
    if stu_id:
        query = query.filter(Employment.stu_id == stu_id)
    if name:
        query = query.filter(Student.name == name)
    if company:
        query = query.filter(Employment.company.like(f"%{company}%"))
    if class_name:
        query = query.filter(ClassInfo.class_name.like(f"%{class_name}%"))
    if salary:
        query = query.filter(Employment.salary >= salary)

    result = []
    for emp, stu_name, class_id_val, class_name_val in query.all():
        result.append({
            "stu_id": emp.stu_id,
            "stu_name": stu_name,
            "employ_open_time": emp.employ_open_time,
            "offer_time": emp.offer_time,
            "company": emp.company,
            "salary": emp.salary,
            "class_id": class_id_val,
            "class_name": class_name_val
        })
    return result


def get_employment_by_stu_id(db: Session, stu_id: int):
    return db.query(Employment).filter(Employment.stu_id == stu_id).first()


def create_employment(db: Session, emp_data: Dict[str, Any]):
    stu_info = Employment(**emp_data)
    db.add(stu_info)
    db.commit()
    db.refresh(stu_info)
    return stu_info


def update_employment(db: Session, stu_id: int, update_data: Dict[str, Any]):
    query = db.query(Employment).filter(
        Employment.stu_id == stu_id,
        Employment.is_deleted == 0
    ).first()
    if not query:
        return None
    for key, value in update_data.items():
        if hasattr(query, key):
            setattr(query, key, value)
    db.commit()
    return query


def delete_employment(db: Session, stu_id: int):
    query = db.query(Employment).filter(
        Employment.stu_id == stu_id,
        Employment.is_deleted == 0
    ).first()
    if query:
        query.is_deleted = 1
        db.commit()
        return query
    return None


def restore_employment(db: Session, stu_id: int):
    query = db.query(Employment).filter(
        Employment.stu_id == stu_id,
        Employment.is_deleted == 1
    ).first()
    if query:
        query.is_deleted = 0
        db.commit()
        return query
    return None
