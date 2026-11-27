from pages.login_page import LoginPage


def test_login_with_invalid_password(driver, registered_user):
    """Негативная авторизация: неверный пароль."""
    driver.get("https://practice.expandtesting.com/login")
    login = LoginPage(driver)

    login.enter_username(registered_user["username"])
    login.enter_password("WrongPassword_!123")
    login.submit()

    # ИСПРАВЛЕНО: сайт выдает именно такой текст ошибки
    assert "Your password is invalid!" in login.error_message().text