import pytest
import os
from driver_factory import create_driver

def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run in headless mode")

@pytest.fixture()
def driver(request):
    # CLI или автоматическое определение CI среды
    headless_cli = request.config.getoption("--headless")
    headless_env = os.getenv("CI", "false").lower() == "true"
    headless = headless_cli or headless_env

    browser = create_driver(headless=headless)
    browser.implicitly_wait(10)
    try:
        browser.maximize_window()
    except Exception:
        pass  # может не поддерживаться в headless

    yield browser
    browser.quit()

@pytest.fixture
def clear_browser(driver):
    def _clear():
        driver.delete_all_cookies()
        driver.execute_script("window.localStorage.clear();")
        driver.execute_script("window.sessionStorage.clear();")
        driver.refresh()
    return _clear