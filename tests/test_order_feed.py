import allure
from pages.feed_page import FeedPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage
from urls import Urls


@allure.suite("Раздел «Лента заказов»")
class TestOrderFeed:

    @allure.title("Клик на заказ открывает всплывающее окно с деталями")
    def test_click_order_opens_details_modal(self, driver):
        feed_page = FeedPage(driver)
        feed_page.open(Urls.FEED_URL)
        feed_page.click_first_order()

        assert feed_page.is_order_details_modal_visible() is True

    @allure.title("Заказы пользователя из «Истории заказов» отображаются в «Ленте заказов»")
    def test_user_orders_from_history_displayed_in_feed(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        profile_page = ProfilePage(authorized_driver)
        feed_page = FeedPage(authorized_driver)

        # Оформляем заказ через UI
        main_page.add_bun_to_order()
        main_page.click_place_order()
        created_number = main_page.get_created_order_number().lstrip("0")
        main_page.close_modal_by_cross()

        # Проверяем в Истории заказов
        main_page.click_personal_account()
        profile_page.wait_profile_loaded()
        profile_page.click_order_history()
        history_numbers = profile_page.get_user_order_numbers()
        assert created_number in history_numbers

        # Проверяем в Ленте заказов
        main_page.click_order_feed()
        feed_numbers = feed_page.get_all_feed_order_numbers()
        assert created_number in feed_numbers

    @allure.title("При создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_completed_counter_increases_after_new_order(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        feed_page = FeedPage(authorized_driver)

        feed_page.open(Urls.FEED_URL)
        initial_total = feed_page.get_total_completed_count()

        main_page.click_constructor()
        main_page.add_bun_to_order()
        main_page.click_place_order()
        main_page.get_created_order_number()
        main_page.close_modal_by_cross()

        main_page.click_order_feed()
        updated_total = feed_page.get_total_completed_count()

        assert updated_total > initial_total

    @allure.title("При создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_today_completed_counter_increases_after_new_order(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        feed_page = FeedPage(authorized_driver)

        feed_page.open(Urls.FEED_URL)
        initial_today = feed_page.get_today_completed_count()

        main_page.click_constructor()
        main_page.add_bun_to_order()
        main_page.click_place_order()
        main_page.get_created_order_number()
        main_page.close_modal_by_cross()

        main_page.click_order_feed()
        updated_today = feed_page.get_today_completed_count()

        assert updated_today > initial_today

    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_new_order_number_appears_in_progress_section(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        feed_page = FeedPage(authorized_driver)

        main_page.add_bun_to_order()
        main_page.click_place_order()
        order_number = main_page.get_created_order_number()
        main_page.close_modal_by_cross()

        main_page.click_order_feed()
        assert feed_page.is_order_in_progress(order_number) is True
