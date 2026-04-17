from fastapi import Depends, APIRouter, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas.employment import Req_Empstu, Res_Empstu, ResEmp, GetEmp, Get_Empstuinfo
from fastapi.security import HTTPAuthorizationCredentials
from schemas.Token import security
from services.employment import (
    get_employment_service,
    add_employment_service,
    update_employment_service,
    delete_employment_service,
    restore_employment_service
)

router = APIRouter()


@router.get("/emp_info", summary="就业信息多条件查询", response_model=GetEmp)
def stu_info(
    stu_id: int = None,
    name: str = None,
    company: str = None,
    salary: float = None,
    class_id: int = None,
    class_name: str = None,
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return get_employment_service(db, stu_id, name, company, salary, class_id, class_name)


@router.post("/emp_add", summary="就业信息添加", response_model=ResEmp)
def emp_add(
    stu: Req_Empstu,
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return add_employment_service(db, stu)


@router.put("/emp_update", summary="更新就业信息", response_model=ResEmp)
def emp_update(
    emp_update: Req_Empstu,
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return update_employment_service(db, emp_update)


@router.delete('/emp_del', summary='删除就业信息', response_model=ResEmp)
def emp_delete(
    stu_id: int,
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return delete_employment_service(db, stu_id)


@router.post('/emp_restore', summary='就业信息恢复', response_model=ResEmp)
def emp_restore(
    stu_id: int,
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return restore_employment_service(db, stu_id)
