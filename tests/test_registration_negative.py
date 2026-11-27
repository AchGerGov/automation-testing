from pages.signup_page import SignUpPage


def test_register_with_mismatched_passwords(driver, fake_user):
    """Негативная регистрация: пароли не совпадают."""
    driver.get("https://practice.expandtesting.com/register")
    signup = SignUpPage(driver)

    signup.enter_username(fake_user["username"])
    signup.enter_password(fake_user["password"])
    signup.enter_confirm_password("DifferentPassword123!")  # Неверный пароль
    signup.submit()

    # Проверяем текст ошибки
    assert "Passwords do not match" in signup.error_message().text