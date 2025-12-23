
from WEB.funnels.pr27nfhph.question1 import Question1

def test_first_option(driver):
    question1 = Question1(driver)
    question1.open_q1()
    question1.click_first_option()

def test_second_option(driver):
    question1 = Question1(driver)
    question1.open_q1()
    question1.click_second_option()

def test_third_option(driver):
    question1 = Question1(driver)
    question1.open_q1()
    question1.click_third_option()

def test_next_button_not_visible(driver):
    question1 = Question1(driver)
    question1.open_q1()
    assert  question1.next_button_not_visible(), "The 'Next' button should be hidden"

def test_answer_option_count(driver):
    question1 = Question1(driver)
    question1.open_q1()

    count = question1.get_answer_options_count()
    assert count == 3, f"Expected 3 answer options, but found: {count}"

def test_header_text(driver):
    question1 = Question1(driver)
    question1.open_q1()

    expected_text = "What would you like to achieve?"
    actual_text = question1.get_header_text()
    assert actual_text == expected_text, f"Text was expected: '{expected_text}', but received: '{actual_text}'"

def test_question_number(driver):
    question1 = Question1(driver)
    question1.open_q1()

    expected_number = "1"
    actual_number = question1.get_question_number()
    assert actual_number == expected_number, f"Expected question number '{expected_number}', got '{actual_number}'"