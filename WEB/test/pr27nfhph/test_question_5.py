from WEB.funnels.pr27nfhph.question5 import Question5

def test_yes_allergies(driver):
    question1 = Question5(driver)
    question1.open_q4()
    question1.click_allergies_yes()

def test_no_allergies(driver):
    question1 = Question5(driver)
    question1.open_q4()
    question1.click_allergies_no()