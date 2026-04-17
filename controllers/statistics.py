from database import get_db
from fastapi import APIRouter, HTTPException, Depends, Query, Path
from schemas.statistics import StatisticsRespond, StudentOver18Response
from fastapi.security import HTTPAuthorizationCredentials
from schemas.Token import security
from services.statistics import (
    get_over18_students_service,
    get_students_all_exams_above_service,
    get_lower60_students_service,
    get_avg_everyscore_by_class_service,
    get_count_by_class_gender_service,
    employment_information_service,
    stu_employ_time_service,
    class_employment_service
)

statistics_router = APIRouter()


@statistics_router.get("/age_obove18", summary='超过18岁学员统计', response_model=StudentOver18Response)
async def get_over18_students(
    db=Depends(get_db),
    class_id: int = Query(None, description="班级id"),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return get_over18_students_service(db, class_id)


@statistics_router.get("/score_over", summary='每次考试高于某分学生')
async def get_students_all_exams_above(
    db=Depends(get_db),
    num: int = Query(70, description="分数"),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return get_students_all_exams_above_service(db, num)


@statistics_router.get("/score_lower60", summary='有几次不及格的学生')
async def get_lower60_students(
    db=Depends(get_db),
    n: int = Query(2, description="不及格次数"),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return get_lower60_students_service(db, n)


@statistics_router.get("/class_avg_score", summary='班级考试平均分')
async def get_avg_everyscore_by_class(
    db=Depends(get_db),
    exam_order: int = Query(None, description="考试次序"),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return get_avg_everyscore_by_class_service(db, exam_order)


@statistics_router.get("/stu_count/{class_id}", summary='班级人数')
async def get_count_by_class_gender(
    db=Depends(get_db),
    class_id: int = Path(description="班级id"),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return get_count_by_class_gender_service(db, class_id)


@statistics_router.get('/salary_rank', response_model=StatisticsRespond, summary='就业薪资排序')
async def salary_statistics(
    db=Depends(get_db),
    rank: str = Query('desc', description='输入desc降序查询，asc升序查询'),
    ranking: int = Query(None, description='输入数字查询该名次前的学生信息'),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return employment_information_service(db, rank, ranking)


@statistics_router.get('/emp_time', response_model=StatisticsRespond, summary='就业时长')
async def employ_time_statistics(
    db=Depends(get_db),
    stu_id: int = Query(None, description='输入学生id查询'),
    class_id: int = Query(None, description='输入班级id查询'),
    rank: str = Query('desc', description='输入desc降序查询，asc升序查询'),
    ranking: int = Query(None, description='输入数字查询该名次前的学生就业时间信息'),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return stu_employ_time_service(db, stu_id, class_id, rank, ranking)


@statistics_router.get('/class_emp_time', response_model=StatisticsRespond, summary='班级平均就业时长')
async def class_employment_statistics(
    db=Depends(get_db),
    class_id: int = Query(None, description='输入班级查询'),
    token: HTTPAuthorizationCredentials = Depends(security)
):
    real_token = token.credentials
    return class_employment_service(db, class_id)
