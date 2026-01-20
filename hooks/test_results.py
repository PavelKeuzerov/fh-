from dataclasses import dataclass
from typing import List, Optional


@dataclass
class TestResult:
    test_name: str
    status: str
    email: Optional[str] = None
    meds: Optional[str] = None
    plan: Optional[str] = None
    appointment_time: Optional[str] = None


class TestResultsStorage:
    def __init__(self):
        self.results: List[TestResult] = []

    def add(self, result: TestResult):
        self.results.append(result)

    def clear(self):
        self.results.clear()


storage = TestResultsStorage()
