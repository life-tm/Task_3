from selenium.webdriver.common.by import By


class ProfilePageLocators:
    ORDER_HISTORY_LINK = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    PROFILE_NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    HISTORY_ORDER_NUMBERS = (By.XPATH, "//div[contains(@class, 'OrderHistory_textBox')]//p[contains(@class, 'text_type_digits-default')]")
