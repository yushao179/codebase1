from fastapi import APIRouter, Depends, Path, Query, Form
from sqlalchemy.orm import Session
from database import get_db
from schemas.class_ import ClassCreate, ClassListResponse, ClassResponse
from datetime import date
from typing import Optional
from fastapi.security import HTTPAuthorizationCredentials
from schemas.Token import security
from services.class_ import (
    get_class_service,
    create_class_service,
    get_class_by_id_service,
    update_class_service,
    delete_class_service
)

cla_router = APIRouter()


@cla_router.get("/cls_query", response_model=ClassListResponse, summary="班级多条件查询")
def get_class(
    class_name: str = Query(None, description="班级名称"),
    head_teacher_id: int = Query(None, description="班主任ID"),
    teacher_id: int = Query(None, description="授课老师ID"),
    start_time: date = Query(None, description="开班时间，格式：YYYY-MM-DD"),
    skip: int = Query(0, ge=0, description='跳过行数'),
    limit: int = Query(10, ge=1, description='获取班级数'),
    db=Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    filters = {
        'class_name': class_name,
        'head_teacher_id': head_teacher_id,
        'teacher_id': teacher_id,
        'start_time': start_time
    }
    return get_class_service(db, skip, limit, filters)


@cla_router.post("/cls_add", summary="创建班级")
def create_class(
    class_info: ClassCreate,
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return create_class_service(db, class_info)


@cla_router.get("/{class_id}", response_model=ClassResponse, summary="班级ID查询")
def get_class_by_id(
    class_id: int = Path(..., ge=0, description='班级ID'),
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return get_class_by_id_service(db, class_id)


@cla_router.put("/cls_update/{class_id}", summary="更新班级")
def update_class(
    class_id: int = Path(..., ge=0, description='指定班级id更新'),
    class_name: str = Form(None, description="班级名称"),
    start_time: date = Form(None, description="开班时间，格式：YYYY-MM-DD"),
    head_teacher_id: Optional[int] = Form(None, description="班主任ID"),
    teacher_id: Optional[int] = Form(None, description="授课老师ID"),
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return update_class_service(
        db,
        class_id=class_id,
        class_name=class_name,
        start_time=start_time,
        head_teacher_id=head_teacher_id,
        teacher_id=teacher_id
    )


@cla_router.delete("/cls_del/{class_id}", summary="删除班级")
def delete_class_api(
    class_id: int = Path(..., ge=0, description='指定班级id删除'),
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return delete_class_service(db, class_id)
