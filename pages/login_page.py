import allure
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step("Нажать ссылку «Восстановить пароль»")
    def click_forgot_password(self):
        self.click_element(LoginPageLocators.FORGOT_PASSWORD_LINK)
