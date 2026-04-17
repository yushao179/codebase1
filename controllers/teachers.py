from database import get_db
from fastapi import APIRouter, Depends, Path, Query, Form
from schemas.teacher import TeacherResponse, TeacherListResponse, CreateRes, MessageResponse, TeacherListItem
from schemas.Token import security
from fastapi.security import HTTPAuthorizationCredentials
from services.teacher import (
    get_teachers_service,
    create_teacher_service,
    update_teacher_service,
    get_teacher_by_id_service,
    delete_teacher_service
)

teacher_router = APIRouter()


@teacher_router.get('/tc_query', name='老师多条件查询', response_model=TeacherListResponse)
async def get_teachers(
    name_search: str = Query('', description='搜索教师姓名，默认为空'),
    phone_search: str = Query('', description=r'筛选教师手机号，输入del搜索手机号为空，默认全部显示'),
    gender_search: str = Query('', pattern=r'^(男|女|del)?$', description='筛选教师性别(可选：男、女、del)，输入del搜索性别为空，默认全部显示'),
    position_search: str = Query('', pattern=r'^(班主任|授课老师|咨询顾问|del)?$', description='筛选教师职位(可选：班主任|授课老师|咨询顾问|del)，输入del搜索职位为空，默认全部显示'),
    page: int = Query(1, ge=1, description='页码，默认为1'),
    size: int = Query(3, ge=1, description='每页数量，默认为3'),
    db=Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return get_teachers_service(db, phone_search, gender_search, position_search, name_search, page, size)


@teacher_router.post('/tc_add', response_model=CreateRes, name='创建老师')
async def create_teacher(
    name: str = Form(..., max_length=20, description='教师姓名'),
    gender: str = Form('', description='教师性别(可选：男、女)', pattern=r'^(男|女)?$'),
    phone: str = Form('', pattern=r'^(1[3-9]\d{9})?$', description='教师手机号'),
    position: str = Form('', pattern=r'^(班主任|授课老师|咨询顾问)?$', description='教师职位(可选：班主任|授课老师|咨询顾问)'),
    db=Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return create_teacher_service(db, name, gender, phone, position)


@teacher_router.put('/tc_update/{teacher_id}', response_model=CreateRes, name='更新老师')
async def update_teacher(
    teacher_id: int = Path(..., description='请输入教师编号'),
    name: str = Form('', max_length=20, description='教师姓名'),
    gender: str = Form('', description='教师性别(可选：男、女,输入del清除已有字段)', pattern=r'^(男|女|del)?$'),
    phone: str = Form('', pattern=r'^(1[3-9]\d{9}|del)?$', description='教师手机号，输入del清除已有字段'),
    position: str = Form('', pattern=r'^(班主任|授课老师|咨询顾问|del)?$', description='可选教师职位：班主任|授课老师|咨询顾问（教师如已绑定班级或学生不能修改为其他职位，输入del清除已有字段）'),
    db=Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return update_teacher_service(db, teacher_id, name, gender, phone, position)


@teacher_router.get('/{teacher_id}', name='老师ID查询', response_model=MessageResponse)
async def get_teacher(
    teacher_id: int = Path(..., title='请输入教师编号', description='老师编号'),
    db=Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    teacher_info = get_teacher_by_id_service(db, teacher_id)
    if teacher_info and len(teacher_info) > 0:
        return MessageResponse(
            message="响应成功",
            code=200,
            data=teacher_info[0]
        )
    else:
        return MessageResponse(message="无此数据", code=404, data=None)


@teacher_router.delete('/tc_del/{teacher_id}', name='删除老师', response_model=MessageResponse)
async def delete_teacher(
    teacher_id: int = Path(..., title='请输入教师编号（教师如已绑定班级不能修改）'),
    db=Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    deleted_data = delete_teacher_service(db, teacher_id)
    return MessageResponse(
        message="删除成功，以下资料已删除",
        code=200,
        data=deleted_data
    )
