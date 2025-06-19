from WEB.funnels.pr27nfhph.question_10 import Question10

def test_nausea_not_sure(driver):
    question10 = Question10(driver)
    question10.open_q10()
    question10.click_nausea_not_sure()

def test_nausea_yes(driver):
    question10 = Question10(driver)
    question10.open_q10()
    question10.click_nausea_yes()

def test_nausea_no(driver):
    question10 = Question10(driver)
    question10.open_q10()
    question10.click_nausea_no()