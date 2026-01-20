import pytest
from hooks.test_results import storage, TestResult
from utils.test_context import get_test_results


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return

    status = "PASSED" if report.passed else "FAILED"

    result = TestResult(
        test_name=item.nodeid,
        status=status,
        email=getattr(item, "email", None),
        meds=getattr(item, "meds", None),
        plan=getattr(item, "plan", None),
        appointment_time=getattr(item, "appointment_time", None),
    )

    storage.add(result)

def pytest_sessionfinish(session, exitstatus):
    results = get_test_results()

    if not results:
        return

    for r in results:
        print()
        print(f"   📧 Email: {r.get('email')}")
        print(f"   💊 MEDS: {r.get('meds')}")

        if r.get("plan"):
            print(f"   ✅ Plan: {r.get('plan')}")

        if r.get("appointment_time"):
            print(f"   🕒 Appointment: {r.get('appointment_time')}")


