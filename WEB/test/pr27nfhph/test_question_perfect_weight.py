import pytest
from WEB.funnels.pr27nfhph.question_perfect_weight import QuestionPerfectWeight

@pytest.fixture
def question_pw(page):
    pw = QuestionPerfectWeight(page)
    pw.open()
    return pw

def test_input_perfect_weight(question_pw):
    question_pw.input_perfect_weight()

def test_input_perfect_weight_and_click_next(question_pw):
    question_pw.input_perfect_weight()
    question_pw.next_button_click()