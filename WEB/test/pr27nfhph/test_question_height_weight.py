from WEB.funnels.pr27nfhph.question_heigh_weight import QuestionHeightWeight

def test_input_height(driver):
    question_hw = QuestionHeightWeight(driver)
    question_hw.open_hw()
    question_hw.input_height()

def test_input_weight(driver):
    question_hw = QuestionHeightWeight(driver)
    question_hw.open_hw()
    question_hw.input_weight()

def test_input_next(driver):
    question_hw = QuestionHeightWeight(driver)
    question_hw.open_hw()
    question_hw.next_button_click()


