
import pytest
from WEB.funnels.pr27nfhph.question1 import Question1

@pytest.fixture
def q1(page):
    question1 = Question1(page)
    question1.open_q1()
    return question1

@pytest.mark.parametrize("option_method", [
    "click_first_option",
    "click_second_option",
    "click_third_option"
])
def test_click_options(q1, option_method):
    getattr(q1, option_method)()

def test_answer_option_count(q1):
    count = q1.get_answer_options_count()
    assert count == 3, f"Expected 3 answer options, but found: {count}"

def test_header_text(q1):
    expected = "What would you like to achieve?"
    actual = q1.get_header_text()
    assert actual == expected, f"Expected: '{expected}', got: '{actual}'"

def test_question_number(q1):
    expected = "1"
    actual = q1.get_question_number()
    assert actual == expected, f"Expected: '{expected}', got: '{actual}'"

