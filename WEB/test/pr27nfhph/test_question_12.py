from WEB.funnels.pr27nfhph.question12 import Question12

def test_diabetes_type_2_yes(driver):
    question12 = Question12(driver)
    question12.open_q12()
    question12.click_diabetes_type_2_yes()

def test_diabetes_type_2_no(driver):
    question12 = Question12(driver)
    question12.open_q12()
    question12.click_diabetes_type_2_no()