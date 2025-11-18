
import pytest
from playwright.sync_api import sync_playwright

def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run tests in headless mode")

@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as playwright:
        yield playwright

@pytest.fixture(scope="function")
def context(playwright_instance, request):
    # Получаем CLI-флаг
    headless_cli = request.config.getoption("--headless")
    headless = headless_cli  # без CI, пока учитываем только флаг

    browser = playwright_instance.chromium.launch(headless=headless)
    context = browser.new_context(viewport={"width": 1920, "height": 1080})
    yield context
    context.close()
    browser.close()

@pytest.fixture(scope="function")
def page(context):
    page = context.new_page()
    yield page
    page.close()

@pytest.fixture
def clear_browser(page):
    def _clear():
        page.context.clear_cookies()
        page.evaluate("window.localStorage.clear();")
        page.evaluate("window.sessionStorage.clear();")
        page.reload()
    return _clear

@pytest.fixture(scope="session")
def user_info():
    """Запрашиваем имя и email один раз перед запуском всех тестов"""
    full_name = input("Введите ваше полное имя: ")
    email = input("Введите ваш email: ")
    return {"full_name": full_name, "email": email}