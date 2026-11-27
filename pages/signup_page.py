from .base_page import BasePage
from .locators import SignUpPageLocators

class SignUpPage(BasePage):
    def enter_username(self, username: str):
        el = self.wait_for(SignUpPageLocators.USERNAME_INPUT)
        el.clear()
        el.send_keys(username)

    def enter_password(self, password: str):
        el = self.wait_for(SignUpPageLocators.PASSWORD_INPUT)
        el.clear()
        el.send_keys(password)

    def enter_confirm_password(self, password: str):
        el = self.wait_for(SignUpPageLocators.CONFIRM_PASSWORD_INPUT)
        el.clear()
        el.send_keys(password)

    def submit(self):
        self.find_element(SignUpPageLocators.SUBMIT_BUTTON).click()

    def success_message(self):
        return self.wait_for(SignUpPageLocators.SUCCESS_ALERT)

    def error_message(self):
        return self.wait_for(SignUpPageLocators.ERROR_ALERT)