from repositories.employment import (
    get_employment_data,
    get_employment_by_stu_id,
    create_employment,
    update_employment,
    delete_employment,
    restore_employment
)
from models.student import Student
from schemas.employment import Req_Empstu, Res_Empstu
from fastapi import HTTPException


def get_employment_service(db, stu_id: int = None, name: str = None, company: str = None,
                           salary: float = None, class_id: int = None, class_name: str = None):
    try:
        info = get_employment_data(db, stu_id, name, company, salary, class_id, class_name)
        if not info:
            raise HTTPException(status_code=404, detail="数据不存在或已删除")
        return {"code": 200, "message": "查询成功", "data": info}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="查询失败")


def add_employment_service(db, stu: Req_Empstu):
    try:
        existing = get_employment_by_stu_id(db, stu.stu_id)
        if existing:
            raise HTTPException(status_code=400, detail="该学生已存在就业信息")

        student = db.query(Student).filter(Student.stu_id == stu.stu_id).first()
        if not student:
            raise HTTPException(status_code=404, detail=f"学生 {stu.stu_id} 不存在")

        emp_data = stu.model_dump()
        info = create_employment(db, emp_data)
        data = Res_Empstu.from_orm(info)
        return {
            "code": 200,
            "message": "添加完成",
            "data": data
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"添加失败：{str(e)}")


def update_employment_service(db, emp_update: Req_Empstu):
    try:
        update_data = emp_update.model_dump(exclude_unset=True)
        info = update_employment(db, emp_update.stu_id, update_data)
        if not info:
            raise HTTPException(status_code=404, detail='更新失败')
        data = Res_Empstu.from_orm(info)
        return {"code": 200, "message": "更新完成", "data": data}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=404, detail='更新失败')


def delete_employment_service(db, stu_id: int):
    try:
        info = delete_employment(db, stu_id)
        if not info:
            raise HTTPException(status_code=404, detail='未找到信息，删除失败')
        data = Res_Empstu.from_orm(info)
        return {"code": 200, "message": "删除完成", "data": data}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=404, detail='未找到信息，删除失败')


def restore_employment_service(db, stu_id: int):
    try:
        info = restore_employment(db, stu_id)
        if not info:
            raise HTTPException(status_code=404, detail='未找到恢复信息，恢复失败')
        data = Res_Empstu.from_orm(info)
        return {"code": 200, "message": "恢复完成", "data": data}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=404, detail='未找到恢复信息，恢复失败')
