import allure
from pages.feed_page import FeedPage
from pages.main_page import MainPage
from urls import Urls


@allure.suite("Проверка основного функционала")
class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    def test_navigate_to_constructor(self, driver):
        feed_page = FeedPage(driver)
        main_page = MainPage(driver)

        feed_page.open(Urls.FEED_URL)
        main_page.click_constructor()

        assert main_page.get_current_url() == f"{Urls.BASE_URL}/"

    @allure.title("Переход по клику на «Лента заказов»")
    def test_navigate_to_order_feed(self, driver):
        main_page = MainPage(driver)
        main_page.click_order_feed()

        assert main_page.get_current_url() == Urls.FEED_URL

    @allure.title("Клик на ингредиент открывает всплывающее окно с деталями")
    def test_click_ingredient_opens_details_modal(self, driver):
        main_page = MainPage(driver)
        main_page.click_first_ingredient()

        assert main_page.is_ingredient_modal_visible() is True

    @allure.title("Всплывающее окно деталей ингредиента закрывается по крестику")
    def test_close_ingredient_modal_by_cross(self, driver):
        main_page = MainPage(driver)
        main_page.click_first_ingredient()
        main_page.close_modal_by_cross()

        assert main_page.is_ingredient_modal_closed() is True

    @allure.title("При добавлении ингредиента в заказ увеличивается его каунтер")
    def test_add_ingredient_increases_counter(self, driver):
        main_page = MainPage(driver)
        initial_counter = main_page.get_ingredient_counter()

        main_page.add_bun_to_order()
        updated_counter = main_page.get_ingredient_counter()

        assert updated_counter > initial_counter

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_authorized_user_can_create_order(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        main_page.add_bun_to_order()
        main_page.click_place_order()

        order_number = main_page.get_created_order_number()
        assert order_number.isdigit()
