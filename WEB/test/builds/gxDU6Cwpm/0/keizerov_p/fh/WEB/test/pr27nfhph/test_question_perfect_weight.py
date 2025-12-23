from WEB.funnels.pr27nfhph.question_perfect_weight import QuestionPerfectWeight

def test_input_perfect_weight(driver):
    question_hw = QuestionPerfectWeight(driver)
    question_hw.open_pw()
    question_hw.input_perfect_weight()

def test_input_next(driver):
    question_hw = QuestionPerfectWeight(driver)
    question_hw.open_pw()
    question_hw.input_perfect_weight()
    question_hw.next_button_click()