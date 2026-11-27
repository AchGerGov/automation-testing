from pages.signup_page import SignUpPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_register_new_user(driver, fake_user):
    """Позитивная регистрация: новый пользователь."""
    driver.get("https://practice.expandtesting.com/register")
    signup = SignUpPage(driver)

    signup.enter_username(fake_user["username"])
    signup.enter_password(fake_user["password"])
    signup.enter_confirm_password(fake_user["password"])
    signup.submit()

    # После регистрации сайт перенаправляет на страницу логина (/login)
    wait = WebDriverWait(driver, 10)
    wait.until(EC.url_contains("login"))

    assert "login" in driver.current_url