from selenium.webdriver.common.by import By


class PasswordRecoveryLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    RECOVER_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    NEW_PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    SHOW_HIDE_PASSWORD_ICON = (By.XPATH, "//div[contains(@class, 'input__icon')]")
    ACTIVE_PASSWORD_FIELD_CONTAINER = (By.XPATH, "//div[contains(@class, 'input_status_active')]")
