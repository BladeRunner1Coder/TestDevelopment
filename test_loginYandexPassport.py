from loginYandexPassport import login_yandex_passport


def test_login_yandex_passport():
    result = login_yandex_passport()
    assert ("Logged in successfully" in result or "Already logged in!" in result), f"Unexpected result: {result}"
