from repositories.statistics import (
    get_over18_students,
    get_count_by_class_gender,
    get_students_all_exams_above,
    get_lower60_students,
    get_avg_everyscore_by_class,
    employment_information,
    stu_employ_time,
    class_employment
)
from fastapi import HTTPException


def get_over18_students_service(db, class_id=None):
    data = get_over18_students(db, class_id)
    return {'code': 200, 'message': '查找成功', 'count': len(data), "data": data}


def get_students_all_exams_above_service(db, num):
    data = get_students_all_exams_above(db, num)
    return {'code': 200, 'message': '查找成功', "data": data}


def get_lower60_students_service(db, n):
    data = get_lower60_students(db, n)
    return {'code': 200, 'message': '查找成功', "data": data}


def get_avg_everyscore_by_class_service(db, exam_order=None):
    data = get_avg_everyscore_by_class(db, exam_order)
    return {'code': 200, 'message': '查找成功', "data": data}


def get_count_by_class_gender_service(db, class_id):
    data = get_count_by_class_gender(db, class_id)
    if data:
        return {'code': 200, 'message': '查找成功', "data": data}
    else:
        raise HTTPException(status_code=404, detail='班级不存在或已被删除')


def employment_information_service(db, rank, ranking):
    result = employment_information(db, rank, ranking)
    if result:
        return {'code': 200, 'message': '查找成功', 'data': result}
    else:
        raise HTTPException(status_code=404, detail='查找失败')


def stu_employ_time_service(db, stu_id, class_id, rank, ranking):
    result = stu_employ_time(db, stu_id, class_id, rank, ranking)
    if result:
        return {'code': 200, 'message': '查找成功', 'data': result}
    else:
        raise HTTPException(status_code=404, detail='查找失败')


def class_employment_service(db, class_id):
    result = class_employment(db, class_id)
    if result:
        return {'code': 200, 'message': '查找成功', 'data': result}
    else:
        raise HTTPException(status_code=404, detail='查找失败')
