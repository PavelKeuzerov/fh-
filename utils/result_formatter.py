from hooks.test_results import TestResult


def format_result(result: TestResult) -> str:
    lines = []

    lines.append(f"🧪 {result.test_name}")
    lines.append(f"📊 Status: {result.status}")

    if result.email:
        lines.append(f"🔹 Email: {result.email}")
    if result.meds:
        lines.append(f"💊 MEDS: {result.meds}")
    if result.plan:
        lines.append(f"✅ Plan: {result.plan}")
    if result.appointment_time:
        lines.append(f"🕒 Appointment: {result.appointment_time}")

    return "\n".join(lines)

def format_result_for_slack(result: TestResult) -> str:
    lines = []

    if result.email:
        lines.append(f"🔹 Email: {result.email}")
    if result.meds:
        lines.append(f"💊 MEDS: {result.meds}")
    if result.plan:
        lines.append(f"✅ Plan: {result.plan}")
    if result.appointment_time:
        lines.append(f"🕒 Appointment: {result.appointment_time}")

    return "\n".join(lines)