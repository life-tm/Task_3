import allure
from locators.password_recovery_locators import PasswordRecoveryLocators
from pages.base_page import BasePage


class PasswordRecoveryPage(BasePage):
    @allure.step("Ввести email и нажать «Восстановить»")
    def submit_email_for_recovery(self, email: str):
        self.enter_text(PasswordRecoveryLocators.EMAIL_INPUT, email)
        self.click_element(PasswordRecoveryLocators.RECOVER_BUTTON)

    @allure.step("Ввести новый пароль и кликнуть по иконке показать/скрыть пароль")
    def toggle_password_visibility(self, password: str):
        self.enter_text(PasswordRecoveryLocators.NEW_PASSWORD_INPUT, password)
        self.click_element(PasswordRecoveryLocators.SHOW_HIDE_PASSWORD_ICON)

    @allure.step("Проверить, что поле ввода пароля активно (подсвечено)")
    def is_password_field_active(self) -> bool:
        return self.find_visible_element(PasswordRecoveryLocators.ACTIVE_PASSWORD_FIELD_CONTAINER).is_displayed()
