import os
import socket

import pytest
from appium.options.ios import XCUITestOptions
from appium.webdriver import webdriver

from utils.result_formatter import format_result_for_slack
from hooks.slack import send_slack_message
from utils.test_context import get_test_results, storage
from hooks.test_results import TestResult

def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run tests in headless mode"
    )


def has_any_data(result: TestResult) -> bool:
    return any([
        result.email,
        result.meds,
        result.plan,
        result.appointment_time,
    ])


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return

    if report.passed:
        result = TestResult(
            test_name=item.nodeid,
            status="PASSED",
            email=getattr(item, "email", None),
            meds=getattr(item, "meds", None),
            plan=getattr(item, "plan", None),
            appointment_time=getattr(item, "appointment_time", None),
        )
        if has_any_data(result):
            storage.add(result)


def pytest_sessionfinish(session, exitstatus):
    results = get_test_results()

    if not results:
        return

    for r in results:
        if not has_any_data(r):
            continue

        print()
        print(f"   📧 Email: {r.email}")
        print(f"   💊 MEDS: {r.meds}")

        if r.plan:
            print(f"   ✅ Plan: {r.plan}")

        if r.appointment_time:
            print(f"   🕒 Appointment: {r.appointment_time}")

        message = format_result_for_slack(r)
        send_slack_message(message)

def is_appium_running(host="localhost", port=4723) -> bool:
    s = socket.socket()
    try:
        s.settimeout(1)
        s.connect((host, port))
        return True
    except Exception:
        return False
    finally:
        s.close()


def pytest_collection_modifyitems(config, items):
    if not is_appium_running():
        for item in items:
            if "appium" in item.keywords:
                item.add_marker(pytest.mark.skip(reason="Appium server is not running"))


@pytest.fixture(scope="function")
def appium_driver():
    opts = XCUITestOptions()

    opts.platformName = os.getenv("IOS_PLATFORM_NAME", "iOS")
    opts.platformVersion = os.getenv("IOS_PLATFORM_VERSION", "26.2")
    opts.deviceName = os.getenv("IOS_DEVICE_NAME", "iPhone 16")
    opts.udid = os.getenv("IOS_UDID", "2ED22DBF-47A9-43B0-B555-9BACBE382985")
    opts.app = os.getenv("IOS_APP_PATH", "/Users/kavichki/Downloads/FuturHealth.app")
    opts.noReset = True
    opts.set_capability("xcodeCommandTimeout", 60000)

    driver = webdriver.Remote("http://localhost:4723", options=opts)
    yield driver
    driver.quit()