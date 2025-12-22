
import pytest
from playwright.sync_api import sync_playwright
from WEB.funnels.mf_staging.q14_med_choice import Q14_med_choice
from WEB.funnels.mf_staging.q39_results_med_choice import Q39_ResultsMedChoice
from WEB.funnels.mf_staging.q40_results_plan_choice import Q40_ResultsPlanChoice
from utils.fake_user import generate_user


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

@pytest.fixture(scope="session")
def med_choice():
    print("\nВыберите медикамент для Q14:")
    print("1 — GLP1_INJECTION")
    print("2 — GLP1_GIP_PILL")
    print("3 — GLP1_PILL")

    value = input("Введите цифру (1–3): ").strip()

    mapping = {
        "1": Q14_med_choice.GLP1_INJECTION,
        "2": Q14_med_choice.GLP1_GIP_PILL,
        "3": Q14_med_choice.GLP1_PILL,
    }

    if value not in mapping:
        print("⚠️ Неверный ввод — по умолчанию выбран GLP1_INJECTION")
        return Q14_med_choice.GLP1_INJECTION

    choice = mapping[value]
    print(f"✅ Вы выбрали: {choice}")
    return choice

@pytest.fixture(scope="session")
def results_plan():
    print("\nВыберите план для страницы результатов:")
    print("1 — 3 Month Program")
    print("2 — Monthly")

    value = input("Введите цифру (1–2): ").strip()

    mapping = {
        "1": "3 Month Program",
        "2": "Monthly",
    }

    if value not in mapping:
        print("⚠️ Неверный ввод — по умолчанию выбран 3 Month Program")
        return "3 Month Program"

    choice = mapping[value]
    print(f"✅ Вы выбрали: {choice}")
    return choice


@pytest.fixture(scope="session")
def results_med_choice():
    print("\nВыберите медикамент на странице результатов:")
    print("1 — Tirzepatide")
    print("2 — Semaglutide")

    value = input("Введите цифру (1–2): ").strip()

    mapping = {
        "1": Q39_ResultsMedChoice.TIRZEPATIDE,
        "2": Q39_ResultsMedChoice.SEMAGLUTIDE,
    }

    if value not in mapping:
        print("⚠️ Неверный ввод — по умолчанию выбран Tirzepatide")
        return Q39_ResultsMedChoice.TIRZEPATIDE

    choice = mapping[value]
    print(f"✅ Вы выбрали: {choice}")
    return choice

@pytest.fixture(scope="session")
def results_plan12_6_3_month():
    print("\nВыберите план для страницы результатов:")
    print("1 — 12 month plan")
    print("2 — 6 month plan")
    print("3 — 12 week plan")

    value = input("Введите цифру (1–3): ").strip()

    mapping = {
        "1": Q40_ResultsPlanChoice.PLAN_12_MONTH,
        "2": Q40_ResultsPlanChoice.PLAN_6_MONTH,
        "3": Q40_ResultsPlanChoice.PLAN_12_WEEK,
    }

    if value not in mapping:
        print("⚠️ Неверный ввод — по умолчанию выбран 12 month plan")
        return Q40_ResultsPlanChoice.PLAN_12_MONTH

    choice = mapping[value]
    print(f"✅ Вы выбрали: {choice}")
    return choice

@pytest.fixture(scope="session")
def generate_user_data():
    return generate_user()

