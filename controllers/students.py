from fastapi import APIRouter, Depends, Form, Path, Query
from sqlalchemy.orm import Session
from database import get_db
from typing import Optional
from fastapi.security import HTTPAuthorizationCredentials
from schemas.Token import security
from services.student import (
    get_student_info_service,
    add_student_service,
    update_student_service,
    delete_student_service,
    query_students_service
)

stu_router = APIRouter()


@stu_router.get("/{stu_id}", summary='学生ID查询')
def get_student_info(
    stu_id: int = Path(..., description='学生ID'),
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return {'code': 200, 'message': '查找成功', 'data': get_student_info_service(db, stu_id)}


@stu_router.post("/stu_add", summary='学生添加')
def student_add(
    class_id: int = Form(..., description="班级编号"),
    name: str = Form(..., description="学生姓名"),
    origin: Optional[str] = Form('', description="籍贯"),
    graduate_school: Optional[str] = Form('', description="毕业院校"),
    major: Optional[str] = Form('', description="专业"),
    enroll_time: Optional[str] = Form(None, description="入学时间"),
    graduate_time: Optional[str] = Form(None, description="毕业时间"),
    education: Optional[str] = Form('', description="学历"),
    advisor_id: Optional[int] = Form(..., description="顾问ID"),
    age: Optional[int] = Form(None, description="年龄"),
    gender: Optional[str] = Form(None, pattern="^$|^[男女]$", description="性别"),
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return add_student_service(
        class_id=class_id,
        name=name,
        origin=origin,
        graduate_school=graduate_school,
        major=major,
        enroll_time=enroll_time,
        graduate_time=graduate_time,
        education=education,
        advisor_id=advisor_id,
        age=age,
        gender=gender,
        db=db
    )


@stu_router.put("/stu_update", summary='学生修改')
def student_alter(
    stu_id: int = Form(..., description='学生ID'),
    class_id: int = Form(None, description="班级编号"),
    name: str = Form('', description="学生姓名"),
    origin: str = Form('', description="籍贯"),
    graduate_school: str = Form('', description="毕业院校"),
    major: str = Form('', description="专业"),
    enroll_time: str = Form('', description="入学时间"),
    graduate_time: str = Form('', description="毕业时间"),
    education: str = Form('', description="学历"),
    advisor_id: Optional[int] = Form(None, description="顾问ID"),
    age: int = Form(None, description="年龄"),
    gender: str = Form('', pattern="^$|^[男女]$", description="性别"),
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return update_student_service(
        db=db,
        class_id=class_id,
        name=name,
        origin=origin,
        graduate_school=graduate_school,
        major=major,
        enroll_time=enroll_time,
        graduate_time=graduate_time,
        education=education,
        advisor_id=advisor_id,
        age=age,
        gender=gender,
        stu_id=stu_id
    )


@stu_router.delete("/stu_del", summary='学生删除')
def student_del(
    stu_id: int = Query(..., description='学生ID'),
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return delete_student_service(db, stu_id)


@stu_router.post("/stu_query", summary='多条件查询学生')
def student_query(
    stu_id: int = Form(None, description="学生编号"),
    class_id: int = Form(None, description="班级编号"),
    name: str = Form('', description="学生姓名"),
    origin: str = Form('', description="籍贯"),
    graduate_school: str = Form('', description="毕业院校"),
    major: str = Form('', description="专业"),
    enroll_time: str = Form('', description="入学时间"),
    graduate_time: str = Form('', description="毕业时间"),
    education: str = Form('', description="学历"),
    advisor_id: int = Form(None, description="顾问ID"),
    max_age: int = Form(120, description="最大年龄"),
    min_age: int = Form(0, description="最小年龄"),
    gender: str = Form('', pattern="^$|^[男女]$", description="性别"),
    is_deleted: int = Form(0, description="是否删除,0:已删除,1:未删除"),
    page: int = Form(1, description="页码"),
    limit: int = Form(10, description="每页数量"),
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return query_students_service(
        db=db,
        class_id=class_id,
        name=name,
        origin=origin,
        graduate_school=graduate_school,
        major=major,
        enroll_time=enroll_time,
        graduate_time=graduate_time,
        education=education,
        advisor_id=advisor_id,
        max_age=max_age,
        min_age=min_age,
        gender=gender,
        is_deleted=is_deleted,
        stu_id=stu_id,
        page=page,
        limit=limit
    )