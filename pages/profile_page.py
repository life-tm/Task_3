import allure
from locators.profile_page_locators import ProfilePageLocators
from pages.base_page import BasePage


class ProfilePage(BasePage):
    @allure.step("Дождаться загрузки профиля")
    def wait_profile_loaded(self):
        self.find_visible_element(ProfilePageLocators.PROFILE_NAME_INPUT)

    @allure.step("Перейти в раздел «История заказов»")
    def click_order_history(self):
        self.click_element(ProfilePageLocators.ORDER_HISTORY_LINK)

    @allure.step("Получить список номеров заказов из истории пользователя")
    def get_user_order_numbers(self) -> list[str]:
        self.find_visible_element(ProfilePageLocators.HISTORY_ORDER_NUMBERS)
        elements = self.driver.find_elements(*ProfilePageLocators.HISTORY_ORDER_NUMBERS)
        return [el.text.lstrip("#0") for el in elements]

    @allure.step("Нажать кнопку «Выход»")
    def click_logout(self):
        self.click_element(ProfilePageLocators.LOGOUT_BUTTON)
