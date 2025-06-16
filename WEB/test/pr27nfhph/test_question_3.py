from WEB.funnels.pr27nfhph.question3 import Question3

def test_first_variant(driver):
    question1 = Question3(driver)
    question1.open_q3()
    question1.click_first_no()