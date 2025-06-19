from WEB.funnels.pr27nfhph.question7 import Question7

def test_not_uncomfortable(driver):
    question7 = Question7(driver)
    question7.open_q7()
    question7.click_not_comfortable()

def test_max_comfortable(driver):
    question7 = Question7(driver)
    question7.open_q7()
    question7.click_max_comfortable()

def test_comfortable(driver):
    question7 = Question7(driver)
    question7.open_q7()
    question7.click_comfortable()

def test_little_uncomfortable(driver):
    question7 = Question7(driver)
    question7.open_q7()
    question7.click_little_uncomfortable()