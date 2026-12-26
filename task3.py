def check_auth(user_login: str, user_password: str) -> str:

    """Функция принимает две строки (логин и пароль), сравнивает их с правильными логином и паролем
    и возвращает после сравнения либо 'Добро пожаловать', либо 'Доступ ограничен'
    """

    if user_login == "admin" and user_password == "password":
        result = 'Добро пожаловать'
    else:
        result = 'Доступ ограничен'

    return result


if __name__ == '__main__':
    login = 'admin'
    password = 'password'
    check_auth(login, password)