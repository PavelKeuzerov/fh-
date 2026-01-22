from utils.test_results import TestResult, storage


def set_test_data(request, **data):
    result = TestResult(
        test_name=request.node.name,
        status="PASSED",
        **data,
    )
    storage.add(result)


def get_test_results() -> list[TestResult]:
    return storage.get_all()
