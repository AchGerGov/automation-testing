from .base_page import BasePage
from .locators import LoginPageLocators


class LoginPage(BasePage):
    def enter_username(self, username: str):
        el = self.wait_for(LoginPageLocators.USERNAME_INPUT)
        el.clear()
        el.send_keys(username)

    def enter_password(self, password: str):
        el = self.wait_for(LoginPageLocators.PASSWORD_INPUT)
        el.clear()
        el.send_keys(password)

    def submit(self):
        self.find_element(LoginPageLocators.SUBMIT_BUTTON).click()

    def error_message(self):
        return self.wait_for(LoginPageLocators.ERROR_ALERT)

    def get_page_heading(self):
        return self.wait_for(LoginPageLocators.PAGE_HEADING)