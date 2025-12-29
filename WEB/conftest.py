
import pytest
from playwright.sync_api import sync_playwright

from WEB.funnels.mf_staging.q40_ResultsPlanChoicePill import Q40_ResultsPlanChoicePill
from WEB.funnels.mf_staging.q14_med_choice import Q14_med_choice
from WEB.funnels.mf_staging.q39_results_med_choice_tirz_OL import Q39_ResultsMedChoiceTirzOL
from WEB.funnels.mf_staging.q40_results_plan_choice_inj import Q40_ResultsPlanChoiceInj
from utils.fake_user import generate_user


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run tests in headless mode")

@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as playwright:
        yield playwright

@pytest.fixture(scope="function")
def context(playwright_instance, request):
    headless_cli = request.config.getoption("--headless")
    headless = headless_cli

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
    full_name = input("Введите ваше полное имя: ")
    email = input("Введите ваш email: ")
    return {"full_name": full_name, "email": email}


@pytest.fixture
def results_plan_pill(page):
    return Q40_ResultsPlanChoicePill(page)

@pytest.fixture(scope="session")
def generate_user_data():
    return generate_user()

@pytest.fixture
def results_meds_choice_ol(page):
    return Q14_med_choice(page)