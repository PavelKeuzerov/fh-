import pytest
from WEB.funnels.pr27nfhph.question_gender import QuestionGender

@pytest.fixture
def question_gender(page):
    qg = QuestionGender(page)
    qg.open_q2_gd()
    return qg

def test_gender_choice_male(question_gender):
    question_gender.click_gd_male()

def test_gender_choice_female(question_gender):
    question_gender.click_gd_female()

def test_gender_count(question_gender):
    count = question_gender.get_gender_count()
    assert count == 2, f"Expected 2 answer options, but found: {count}"

def test_question_number(question_gender):
    expected_number = "2"
    actual_number = question_gender.get_question_number()
    assert actual_number == expected_number, f"Expected question number '{expected_number}', got '{actual_number}'"