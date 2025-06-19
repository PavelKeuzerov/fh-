from WEB.funnels.pr27nfhph.question3 import Question3

def test_first_variant(driver):
    question3 = Question3(driver)
    question3.open_q3()
    question3.click_first_no()