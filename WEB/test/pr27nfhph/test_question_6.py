from WEB.funnels.pr27nfhph.question6 import Question6

def test_know_never(driver):
    question6 = Question6(driver)
    question6.open_q6()
    question6.click_know_never()

def test_know_not_much(driver):
    question6 = Question6(driver)
    question6.open_q6()
    question6.click_know_not_much()

def test_know_medications(driver):
    question6 = Question6(driver)
    question6.open_q6()
    question6.click_know_medications()