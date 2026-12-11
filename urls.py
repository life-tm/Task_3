class Urls:
    BASE_URL = "https://qa-stellarburgers.education-services.ru"

    LOGIN_URL = f"{BASE_URL}/login"
    FORGOT_PASSWORD_URL = f"{BASE_URL}/forgot-password"
    RESET_PASSWORD_URL = f"{BASE_URL}/reset-password"
    PROFILE_URL = f"{BASE_URL}/account/profile"
    ORDER_HISTORY_URL = f"{BASE_URL}/account/order-history"
    FEED_URL = f"{BASE_URL}/feed"

    # API для подготовки и очистки тестовых данных
    API_REGISTER = f"{BASE_URL}/api/auth/register"
    API_USER = f"{BASE_URL}/api/auth/user"
    API_INGREDIENTS = f"{BASE_URL}/api/ingredients"
    API_ORDERS = f"{BASE_URL}/api/orders"
