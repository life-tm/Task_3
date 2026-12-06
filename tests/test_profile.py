import allure
from pages.main_page import MainPage
from pages.profile_page import ProfilePage
from urls import Urls


@allure.suite("Личный кабинет")
class TestProfile:

    @allure.title("Переход по клику на «Личный кабинет»")
    def test_navigate_to_personal_account(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        profile_page = ProfilePage(authorized_driver)

        main_page.click_personal_account()
        profile_page.wait_profile_loaded()

        assert profile_page.get_current_url() == Urls.PROFILE_URL

    @allure.title("Переход в раздел «История заказов»")
    def test_navigate_to_order_history(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        profile_page = ProfilePage(authorized_driver)

        main_page.click_personal_account()
        profile_page.wait_profile_loaded()
        profile_page.click_order_history()

        assert profile_page.get_current_url() == Urls.ORDER_HISTORY_URL

    @allure.title("Выход из аккаунта в личном кабинете")
    def test_logout_from_profile(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        profile_page = ProfilePage(authorized_driver)

        main_page.click_personal_account()
        profile_page.wait_profile_loaded()
        profile_page.click_logout()
        profile_page.wait_for_url_contains("/login")

        assert profile_page.get_current_url() == Urls.LOGIN_URL
