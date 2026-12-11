from selenium.webdriver.common.by import By


class FeedPageLocators:
    FIRST_ORDER_CARD = (By.XPATH, "(//li[contains(@class, 'OrderHistory_listItem')])[1]")
    ORDER_DETAILS_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//p[text()='Cостав']")
    TOTAL_COMPLETED_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p[contains(@class, 'OrderFeed_number')]")
    TODAY_COMPLETED_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p[contains(@class, 'OrderFeed_number')]")
    IN_PROGRESS_ORDER_NUMBERS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]//li[contains(@class, 'text_type_digits-default')]")
    ALL_FEED_ORDER_NUMBERS = (By.XPATH, "//div[contains(@class, 'OrderHistory_textBox')]//p[contains(@class, 'text_type_digits-default')]")
