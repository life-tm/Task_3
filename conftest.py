import pytest
import requests
from selenium import webdriver
from helpers import generate_user_data
from urls import Urls


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        browser = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        browser = webdriver.Firefox(options=options)

    browser.get(Urls.BASE_URL)
    yield browser
    browser.quit()


@pytest.fixture
def created_user():
    """Создаёт пользователя через API перед тестом и удаляет после завершения."""
    payload = generate_user_data()
    response = requests.post(Urls.API_REGISTER, json=payload)
    data = response.json()
    access_token = data.get("accessToken")
    refresh_token = data.get("refreshToken")

    yield {
        "email": payload["email"],
        "password": payload["password"],
        "name": payload["name"],
        "accessToken": access_token,
        "refreshToken": refresh_token,
    }

    if access_token:
        requests.delete(Urls.API_USER, headers={"Authorization": access_token})


@pytest.fixture
def authorized_driver(driver, created_user):
    """Авторизует пользователя в браузере через localStorage без лишних UI-шагов."""
    driver.execute_script(
        "window.localStorage.setItem('accessToken', arguments[0]);"
        "window.localStorage.setItem('refreshToken', arguments[1]);",
        created_user["accessToken"],
        created_user["refreshToken"],
    )
    driver.refresh()
    return driver
