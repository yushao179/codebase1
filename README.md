# 学生管理系统

一个基于FastAPI框架的学生管理系统，采用MVC设计模式，实现了学生、班级、教师、成绩、就业信息的管理以及统计分析功能。

## 项目结构

```
student_management_system_fin/
├── controllers/              # 控制器层 - 仅接收请求和返回响应
│   ├── __init__.py
│   ├── students.py           # 学生模块控制器
│   ├── classes.py            # 班级模块控制器
│   ├── teachers.py           # 教师模块控制器
│   ├── scores.py             # 成绩模块控制器
│   ├── employment.py         # 就业模块控制器
│   ├── statistics.py         # 统计模块控制器
│   └── login.py              # 登录模块控制器
│
├── services/                 # 服务层 - 处理业务逻辑
│   ├── __init__.py
│   ├── student.py
│   ├── class_.py
│   ├── teacher.py
│   ├── score.py
│   ├── employment.py
│   ├── statistics.py
│   └── login.py
│
├── repositories/             # 数据访问层 - 仅数据库操作
│   ├── __init__.py
│   ├── student.py
│   ├── class_.py
│   ├── teacher.py
│   ├── score.py
│   ├── employment.py
│   ├── statistics.py
│   └── login.py
│
├── models/                   # 模型层 - 数据库表结构
│   ├── __init__.py
│   ├── student.py
│   ├── class_.py
│   ├── teacher.py
│   ├── score.py
│   ├── employment.py
│   ├── login.py
│   └── account.py
│
├── schemas/                  # 模式层 - 请求体、响应体模型
│   ├── __init__.py
│   ├── student.py
│   ├── class_.py
│   ├── teacher.py
│   ├── score.py
│   ├── employment.py
│   ├── statistics.py
│   ├── login.py
│   ├── Token.py
│   └── middleware.py
│
├── database.py               # 数据库连接配置
├── main.py                   # 应用入口
├── requirements.txt          # 项目依赖
├── README.md                 # 项目说明
├── .gitignore                # Git忽略文件
├── Dockerfile                # Docker构建文件
└── .dockerignore             # Docker忽略文件
```

## 技术栈

- **框架**: FastAPI >= 0.100.0
- **Web服务器**: Uvicorn
- **数据库**: SQLAlchemy + PyMySQL
- **数据验证**: Pydantic V2
- **认证**: JWT + bcrypt
- **容器化**: Docker

## 功能模块

1. **学生管理**：学生信息的增删改查
2. **班级管理**：班级信息的管理
3. **教师管理**：教师信息的管理
4. **成绩管理**：学生成绩的管理
5. **就业管理**：学生就业信息的管理
6. **统计分析**：学生数据的统计分析
7. **用户登录**：基于JWT的认证系统

## 快速开始

### 环境要求

- Python 3.9+
- MySQL 5.7+

### 安装依赖

```bash
pip install -r requirements.txt
```

### 数据库配置

1. 创建数据库
2. 执行 `sql` 目录下的数据库初始化脚本
3. 修改 `database.py` 中的数据库连接配置

### 运行项目

```bash
python main.py
```

### 访问API文档

项目启动后，可通过以下地址访问Swagger API文档：
- http://127.0.0.1:8000/docs

## Docker部署

### 构建镜像

```bash
docker build -t student-management-system .
```

### 运行容器

```bash
docker run -d -p 8000:8000 --name student-system student-management-system
```

## 项目特点

- **MVC架构**：清晰的分层结构，职责明确
- **RESTful API**：规范的API设计
- **JWT认证**：安全的用户认证机制
- **数据验证**：使用Pydantic进行数据验证
- **容器化**：支持Docker部署
- **自动API文档**：集成Swagger UI

## 许可证

MIT
