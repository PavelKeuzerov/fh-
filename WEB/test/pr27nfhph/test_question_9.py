from WEB.funnels.pr27nfhph.question9 import Question9

def test_side_effects_not_concerned(driver):
    question9 = Question9(driver)
    question9.open_q9()
    question9.click_side_effects_not_concerned()

def test_side_effects_very_concerned(driver):
    question9 = Question9(driver)
    question9.open_q9()
    question9.click_side_effects_very_concerned()

def test_side_effects_somewhat_concerned(driver):
    question9 = Question9(driver)
    question9.open_q9()
    question9.click_side_effects_somewhat_concerned()