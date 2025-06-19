from WEB.funnels.pr27nfhph.question_gender import QuestionGender

def test_gender_choice_male(driver):
    question_gender = QuestionGender(driver)
    question_gender.open_q2_gd()
    question_gender.click_gd_male()

def test_gender_choice_female(driver):
    question_gender = QuestionGender(driver)
    question_gender.open_q2_gd()
    question_gender.click_gd_female()

def test_gender_count(driver):
    question_gender = QuestionGender(driver)
    question_gender.open_q2_gd()

    count = question_gender.get_gender_count()
    assert count == 2, f"Expected 2 answer options, but found: {count}"

def test_question_number(driver):
    question_gender = QuestionGender(driver)
    question_gender.open_q2_gd()

    expected_number = "2"
    actual_number = question_gender.get_question_number()
    assert actual_number == expected_number, f"Expected question number '{expected_number}', got '{actual_number}'"