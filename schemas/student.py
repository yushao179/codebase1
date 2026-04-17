from typing import Optional, Union
from pydantic import BaseModel, Field
from datetime import datetime


class StudentResponse(BaseModel):
    stu_id: int
    class_id: int
    name: str
    origin: Optional[str] = None
    graduate_school: Optional[str] = None
    major: Optional[str] = None
    enroll_time: Optional[datetime] = None
    graduate_time: Optional[datetime] = None
    education: Optional[str] = None
    advisor_id: Optional[int] = None
    age: Optional[int] = None
    gender: Optional[str] = None
    
    class Config:
        from_attributes = True


class StudentCreateRequest(BaseModel):
    class_id: int = Field(..., description="班级编号")
    name: str = Field(..., description="学生姓名")
    origin: Optional[str] = Field('', description="籍贯")
    graduate_school: Optional[str] = Field('', description="毕业院校")
    major: Optional[str] = Field('', description="专业")
    enroll_time: Optional[str] = Field(None, description="入学时间")
    graduate_time: Optional[str] = Field(None, description="毕业时间")
    education: Optional[str] = Field('', description="学历")
    advisor_id: Optional[int] = Field(..., description="顾问ID")
    age: Optional[int] = Field(None, description="年龄")
    gender: Optional[str] = Field(None, pattern="^$|^[男女]$", description="性别")


class StudentUpdateRequest(BaseModel):
    stu_id: int = Field(..., description='学生ID')
    class_id: Optional[int] = Field(None, description="班级编号")
    name: Optional[str] = Field('', description="学生姓名")
    origin: Optional[str] = Field('', description="籍贯")
    graduate_school: Optional[str] = Field('', description="毕业院校")
    major: Optional[str] = Field('', description="专业")
    enroll_time: Optional[str] = Field('', description="入学时间")
    graduate_time: Optional[str] = Field('', description="毕业时间")
    education: Optional[str] = Field('', description="学历")
    advisor_id: Optional[int] = Field(None, description="顾问ID")
    age: Optional[int] = Field(None, description="年龄")
    gender: Optional[str] = Field('', pattern="^$|^[男女]$", description="性别")


class StudentQueryRequest(BaseModel):
    stu_id: Optional[int] = Field(None, description="学生编号")
    class_id: Optional[int] = Field(None, description="班级编号")
    name: Optional[str] = Field('', description="学生姓名")
    origin: Optional[str] = Field('', description="籍贯")
    graduate_school: Optional[str] = Field('', description="毕业院校")
    major: Optional[str] = Field('', description="专业")
    enroll_time: Optional[str] = Field('', description="入学时间")
    graduate_time: Optional[str] = Field('', description="毕业时间")
    education: Optional[str] = Field('', description="学历")
    advisor_id: Optional[int] = Field(None, description="顾问ID")
    max_age: int = Field(120, description="最大年龄")
    min_age: int = Field(0, description="最小年龄")
    gender: Optional[str] = Field('', pattern="^$|^[男女]$", description="性别")
    is_deleted: int = Field(0, description="是否删除,0:已删除,1:未删除")
    page: int = Field(1, description="页码")
    limit: int = Field(10, description="每页数量")


class StudentListResponse(BaseModel):
    code: int
    message: str
    data: Optional[Union[list, dict]] = None
    total_value: Optional[int] = None


class StudentDetailResponse(BaseModel):
    code: int
    message: str
    data: Optional[Union[StudentResponse, str]] = None


class StudentOperationResponse(BaseModel):
    code: int
    message: str
    stu_id: Optional[Union[int, dict]] = None
