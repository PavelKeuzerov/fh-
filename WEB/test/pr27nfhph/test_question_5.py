from WEB.funnels.pr27nfhph.question5 import Question5

def test_yes_allergies(driver):
    question5 = Question5(driver)
    question5.open_q5()
    question5.click_allergies_yes()

def test_no_allergies(driver):
    question5 = Question5(driver)
    question5.open_q5()
    question5.click_allergies_no()