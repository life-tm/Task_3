import allure
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators.main_page_locators import MainPageLocators


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    @allure.step("Открыть URL: {url}")
    def open(self, url: str):
        self.driver.get(url)

    def find_visible_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_visible_elements(self, locator):
        self.find_visible_element(locator)
        return self.driver.find_elements(*locator)

    def click_element(self, locator):
        self.wait.until(EC.invisibility_of_element_located(MainPageLocators.MODAL_OVERLAY))
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    def click_visible_element(self, locator):
        """Клик по видимому элементу без ожидания исчезновения оверлея (для кнопок внутри модальных окон)."""
        element = self.find_visible_element(locator)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    def enter_text(self, locator, text: str):
        element = self.find_visible_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator) -> str:
        return self.find_visible_element(locator).text

    def get_current_url(self) -> str:
        return self.driver.current_url

    def wait_for_url_contains(self, partial_url: str):
        self.wait.until(EC.url_contains(partial_url))

    def wait_invisibility(self, locator) -> bool:
        return bool(self.wait.until(EC.invisibility_of_element_located(locator)))

    def wait_until(self, condition):
        return self.wait.until(condition)

    def drag_and_drop_element(self, source_locator, target_locator):
        source = self.find_visible_element(source_locator)
        target = self.find_visible_element(target_locator)
        js_drag_drop = """
            const source = arguments[0];
            const target = arguments[1];
            const dataTransfer = new DataTransfer();
            source.dispatchEvent(new DragEvent('dragstart', { bubbles: true, cancelable: true, dataTransfer }));
            target.dispatchEvent(new DragEvent('dragenter', { bubbles: true, cancelable: true, dataTransfer }));
            target.dispatchEvent(new DragEvent('dragover', { bubbles: true, cancelable: true, dataTransfer }));
            target.dispatchEvent(new DragEvent('drop', { bubbles: true, cancelable: true, dataTransfer }));
            source.dispatchEvent(new DragEvent('dragend', { bubbles: true, cancelable: true, dataTransfer }));
        """
        self.driver.execute_script(js_drag_drop, source, target)
