import pytest
from faker import Faker
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


@pytest.fixture()
def driver():
    """Создаёт браузер Chrome и закрывает его после теста."""
    options = Options()
    options.add_argument("--window-size=1920,1080")
    options.add_argument('--ignore-certificate-errors')
    options.add_argument('--ignore-ssl-errors')
    options.add_argument('--no-proxy-server')
    options.page_load_strategy = 'eager'
    options.add_experimental_option('excludeSwitches', ['enable-logging'])

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


@pytest.fixture()
def fake_user():
    """Генерирует уникальные данные."""
    fake = Faker()
    return {
        "username": f"user{fake.random_int(10000, 99999)}",
        "password": "StrongPass123!",
    }


@pytest.fixture()
def registered_user(driver, fake_user):
    """Регистрирует пользователя. Сайт перекинет на страницу логина."""
    driver.get("https://practice.expandtesting.com/register")
    wait = WebDriverWait(driver, 10)

    # Заполняем и отправляем форму
    wait.until(EC.presence_of_element_located((By.ID, "username"))).send_keys(fake_user["username"])
    driver.find_element(By.ID, "password").send_keys(fake_user["password"])

    # ВОТ ЗДЕСЬ БЫЛА ЛИШНЯЯ СКОБКА, ТЕПЕРЬ ВСЁ ПРАВИЛЬНО:
    driver.find_element(By.ID, "confirmPassword").send_keys(fake_user["password"])

    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    # Ждем, пока сайт перенаправит нас на страницу /login
    wait.until(EC.url_contains("login"))

    # Пользователь создан, но мы на странице входа. Возвращаем его данные для тестов логина.
    yield fake_user