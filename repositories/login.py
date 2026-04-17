from models.login import Login
from models.teacher import Teacher
from schemas.login import verify_password, get_password_hash


def get_login_by_username(db, username):
    return db.query(Login).filter(Login.username == username).first()


def get_teacher_by_name_and_phone(db, name, phone):
    return db.query(Teacher).filter(Teacher.name == name, Teacher.phone == phone).first()


def create_login(db, login_data):
    new_login = Login(**login_data)
    db.add(new_login)
    db.commit()
    return new_login
