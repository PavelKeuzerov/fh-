from WEB.funnels.pr27nfhph.question_perfect_weight import QuestionPerfectWeight

def test_input_perfect_weight(driver):
    question_pw = QuestionPerfectWeight(driver)
    question_pw.open_pw()
    question_pw.input_perfect_weight()

def test_input_next(driver):
    question_pw = QuestionPerfectWeight(driver)
    question_pw.open_pw()
    question_pw.input_perfect_weight()
    question_pw.next_button_click()