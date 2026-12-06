import allure
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.password_recovery_page import PasswordRecoveryPage
from urls import Urls


@allure.suite("Восстановление пароля")
class TestPasswordRecovery:

    @allure.title("Переход на страницу восстановления пароля по кнопке «Восстановить пароль»")
    def test_navigate_to_password_recovery_page(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)

        main_page.click_personal_account()
        login_page.click_forgot_password()

        assert login_page.get_current_url() == Urls.FORGOT_PASSWORD_URL

    @allure.title("Ввод почты и клик по кнопке «Восстановить» переводит на сброс пароля")
    def test_submit_email_redirects_to_reset_password(self, driver, created_user):
        recovery_page = PasswordRecoveryPage(driver)
        recovery_page.open(Urls.FORGOT_PASSWORD_URL)

        recovery_page.submit_email_for_recovery(created_user["email"])
        recovery_page.wait_for_url_contains("/reset-password")

        assert recovery_page.get_current_url() == Urls.RESET_PASSWORD_URL

    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным")
    def test_show_password_button_highlights_field(self, driver, created_user):
        recovery_page = PasswordRecoveryPage(driver)
        recovery_page.open(Urls.FORGOT_PASSWORD_URL)
        recovery_page.submit_email_for_recovery(created_user["email"])
        recovery_page.wait_for_url_contains("/reset-password")

        recovery_page.toggle_password_visibility("NewPassword123")

        assert recovery_page.is_password_field_active() is True
