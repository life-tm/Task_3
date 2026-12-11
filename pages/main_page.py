import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Нажать кнопку «Личный кабинет»")
    def click_personal_account(self):
        self.click_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step("Нажать кнопку «Конструктор»")
    def click_constructor(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Нажать кнопку «Лента заказов»")
    def click_order_feed(self):
        self.click_element(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Кликнуть по первому ингредиенту")
    def click_first_ingredient(self):
        self.click_element(MainPageLocators.FIRST_BUN_INGREDIENT)

    @allure.step("Проверить, что окно деталей ингредиента отображается")
    def is_ingredient_modal_visible(self) -> bool:
        return self.find_visible_element(MainPageLocators.INGREDIENT_MODAL_HEADER).is_displayed()

    @allure.step("Закрыть модальное окно кликом по крестику")
    def close_modal_by_cross(self):
        self.click_visible_element(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Проверить, что окно деталей ингредиента закрыто")
    def is_ingredient_modal_closed(self) -> bool:
        return self.wait_invisibility(MainPageLocators.INGREDIENT_MODAL_HEADER)

    @allure.step("Перетащить ингредиент в конструктор")
    def add_bun_to_order(self):
        self.drag_and_drop_element(
            MainPageLocators.FIRST_BUN_INGREDIENT,
            MainPageLocators.BASKET_DROP_AREA,
        )

    @allure.step("Получить значение счётчика ингредиента")
    def get_ingredient_counter(self) -> int:
        return int(self.get_text(MainPageLocators.FIRST_BUN_COUNTER))

    @allure.step("Нажать кнопку «Оформить заказ»")
    def click_place_order(self):
        self.click_element(MainPageLocators.PLACE_ORDER_BUTTON)

    @allure.step("Получить номер оформленного заказа из модального окна")
    def get_created_order_number(self) -> str:
        self.wait_until(
            lambda _: self.get_text(MainPageLocators.ORDER_NUMBER_IN_MODAL) != "9999"
        )
        return self.get_text(MainPageLocators.ORDER_NUMBER_IN_MODAL)
