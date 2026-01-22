from dataclasses import dataclass
from typing import Optional


@dataclass
class TestResult:
    test_name: str
    status: str
    email: Optional[str] = None
    meds: Optional[str] = None
    plan: Optional[str] = None
    appointment_time: Optional[str] = None


class TestResultStorage:
    def __init__(self):
        self._results: list[TestResult] = []

    def add(self, result: TestResult):
        self._results.append(result)

    def get_all(self) -> list[TestResult]:
        return self._results


storage = TestResultStorage()
