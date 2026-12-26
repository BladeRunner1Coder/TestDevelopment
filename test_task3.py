import pytest
from task3 import check_auth


params = [
            ("admin", "password", 'Добро пожаловать'),
            ("login", "password", 'Доступ ограничен'),
            ("login", "pass", 'Доступ ограничен'),
            ("admin", "pass", 'Доступ ограничен'),
            ("admin", "", 'Доступ ограничен'),
            ("", "password", 'Доступ ограничен'),
            ("", "", 'Доступ ограничен'),
            ("login", "", 'Доступ ограничен'),
            ("", "pass", 'Доступ ограничен'),
            (None, None, 'Доступ ограничен'),
            ("admin", None, 'Доступ ограничен'),
            (None, "password", 'Доступ ограничен'),
            (123, "password", 'Доступ ограничен'),
            ("admin", 123, 'Доступ ограничен'),
            (123, 456, 'Доступ ограничен')
        ]

@pytest.mark.parametrize('login, password, expected', params)
def test_check_auth(login, password, expected):
    assert check_auth(login, password) == expected


bad_params = [
            (None, None, 'Добро пожаловать'),
            ("admin", None, 'Добро пожаловать'),
            (None, "password", 'Добро пожаловать'),
            (123, "password", 'Добро пожаловать'),
            ("admin", 123, 'Добро пожаловать'),
            (123, 456, 'Добро пожаловать')
        ]

@pytest.mark.xfail
@pytest.mark.parametrize('login, password, expected', bad_params)
def test_bad_check_auth(login, password, expected):
    assert check_auth(login, password) == expected