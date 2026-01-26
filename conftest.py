import pytest
from utils.result_formatter import format_result_for_slack
from hooks.slack import send_slack_message
from utils.test_context import get_test_results, storage
from hooks.test_results import TestResult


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

