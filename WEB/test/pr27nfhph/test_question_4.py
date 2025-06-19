from WEB.funnels.pr27nfhph.question4 import Question4

def test_yes_variant(driver):
    question4 = Question4(driver)
    question4.open_q4()
    question4.click_option_yes()

def test_no_variant(driver):
    question4 = Question4(driver)
    question4.open_q4()
    question4.click_option_no()