from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

# Базовый URL нового сайта
BASE_URL = "https://practice.expandtesting.com"

class BasePage:
    """Базовый класс для всех Page Object."""
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_for(self, locator):
        try:
            return self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            raise AssertionError(f"Элемент {locator} не найден за 10 секунд.")

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def redirect_to(self, path: str):
        self.driver.get(f"{BASE_URL}/{path.lstrip('/')}")