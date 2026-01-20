_test_results: list[dict] = []


def set_test_data(request, **data):
    record = {
        "test_name": request.node.name,
        **data,
    }
    _test_results.append(record)


def get_test_results() -> list[dict]:
    return _test_results
