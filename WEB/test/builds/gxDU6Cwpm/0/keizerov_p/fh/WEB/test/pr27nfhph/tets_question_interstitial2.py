from WEB.funnels.pr27nfhph.question_interstitial2 import QuestionInterstitial2

def test_input_button_click(driver):
    question_inter1 = QuestionInterstitial2(driver)
    question_inter1.open_interstitial2()
    question_inter1.next_button_click()