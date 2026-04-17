from repositories.login import (
    get_login_by_username,
    get_teacher_by_name_and_phone,
    create_login
)
from schemas.login import verify_password, get_password_hash, LoginRegistration


def user_login_service(db, username, password):
    try:
        user_information = get_login_by_username(db, username)
        if not user_information:
            return None
        if not verify_password(password, user_information.password):
            return None
        return username
    except Exception as e:
        db.rollback()
        print(f'登入错误：{e}')
        return None


def user_register_service(db, user: LoginRegistration):
    hashed_pwd = get_password_hash(user.password)
    try:
        teacher_db = get_teacher_by_name_and_phone(db, user.name, user.phone)
        if not teacher_db:
            return None

        existing_user = get_login_by_username(db, user.username)
        if existing_user:
            return None

        login_data = {
            'username': user.username,
            'password': hashed_pwd,
            'phone': user.phone
        }
        new_user = create_login(db, login_data)
        return [new_user.username]
    except Exception as e:
        db.rollback()
        print(f'注册失败：{e}')
        return None
