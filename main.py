from controllers import students
from controllers import teachers
from controllers import classes
from controllers import employment
from controllers import scores
from controllers import statistics
from controllers import login
from fastapi import FastAPI,Request
from schemas.middleware import auth_middleware
app = FastAPI(title='沃林学生管理系统',version='1.0.9')

@app.get('/')
async def root():
    return {'message': 'Hello World'}

# 添加中间件
app.middleware("http")(auth_middleware)

# 导入子路由
# app.include_router(auth.auth_router)
app.include_router(login.login_router,prefix='/login',tags=['登入模块'])
app.include_router(students.stu_router,prefix='/students', tags=["学生模块"])
app.include_router(classes.cla_router,prefix='/classes', tags=["班级模块"])
app.include_router(teachers.teacher_router,prefix='/teachers', tags=["老师模块"])
app.include_router(scores.score_router,prefix='/scores', tags=["成绩模块"])
app.include_router(employment.router,prefix='/employment', tags=["就业信息模块"])
app.include_router(statistics.statistics_router,prefix='/statistics', tags=["统计分析模块"])

if __name__ == '__main__':
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000,reload=True)
<<<<<<< HEAD
#增加了Git
# 添加第二行代码

