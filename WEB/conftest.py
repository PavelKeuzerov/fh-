import pytest
from selenium import webdriver

@pytest.fixture()
def driver():
    browser = webdriver.Chrome()
    browser.implicitly_wait(10)
    browser.maximize_window()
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
