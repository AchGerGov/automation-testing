from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login_with_valid_credentials(driver, registered_user):
    """Позитивная авторизация: вход с правильными данными."""
    driver.get("https://practice.expandtesting.com/login")
    login = LoginPage(driver)

    login.enter_username(registered_user["username"])
    login.enter_password(registered_user["password"])
    login.submit()

    # При успехе сайт перенаправляет на "Secure Area"
    wait = WebDriverWait(driver, 10)
    heading = wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
    assert "Secure Area" in heading.text