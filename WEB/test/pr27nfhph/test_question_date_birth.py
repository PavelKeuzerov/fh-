from WEB.funnels.pr27nfhph.question_date_birth import QuestionDateBirth

def test_input_db(driver):
    question_db = QuestionDateBirth(driver)
    question_db.open_q3_db()
    question_db.input_dp()

def test_click_button_next(driver):
    question_db = QuestionDateBirth(driver)
    question_db.open_q3_db()
    question_db.next_button_click()

def test_check_tearDown(driver):
    question_db = QuestionDateBirth(driver)
    question_db.open_q3_db()
    question_db.check_tearDown()
