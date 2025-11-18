import pytest
from WEB.funnels.pr27nfhph.question_date_birth import QuestionDateBirth

@pytest.fixture
def q_db(page):
    question_db = QuestionDateBirth(page)
    question_db.open_q3_db()
    return question_db

def test_input_db(q_db):
    q_db.input_dp()

def test_click_button_next(q_db):
    q_db.input_dp()
    q_db.next_button_click()

def test_check_tearDown(q_db):
    q_db.check_tearDown()