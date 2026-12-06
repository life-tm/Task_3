import allure
from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage


class FeedPage(BasePage):
    @allure.step("Кликнуть на первый заказ в ленте")
    def click_first_order(self):
        self.click_element(FeedPageLocators.FIRST_ORDER_CARD)

    @allure.step("Проверить, что окно деталей заказа отображается")
    def is_order_details_modal_visible(self) -> bool:
        return self.find_visible_element(FeedPageLocators.ORDER_DETAILS_MODAL).is_displayed()

    @allure.step("Получить счётчик «Выполнено за всё время»")
    def get_total_completed_count(self) -> int:
        return int(self.get_text(FeedPageLocators.TOTAL_COMPLETED_COUNTER))

    @allure.step("Получить счётчик «Выполнено за сегодня»")
    def get_today_completed_count(self) -> int:
        return int(self.get_text(FeedPageLocators.TODAY_COMPLETED_COUNTER))

    @allure.step("Получить список всех номеров заказов в ленте")
    def get_all_feed_order_numbers(self) -> list[str]:
        self.find_visible_element(FeedPageLocators.ALL_FEED_ORDER_NUMBERS)
        elements = self.driver.find_elements(*FeedPageLocators.ALL_FEED_ORDER_NUMBERS)
        return [el.text.lstrip("#0") for el in elements]

    @allure.step("Дождаться появления номера заказа {order_number} в разделе «В работе»")
    def is_order_in_progress(self, order_number: str) -> bool:
        clean_number = order_number.lstrip("0")
        self.wait.until(
            lambda d: any(
                clean_number in el.text
                for el in d.find_elements(*FeedPageLocators.IN_PROGRESS_ORDER_NUMBERS)
            )
        )
        return True
