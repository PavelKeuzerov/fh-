from WEB.funnels.pr27nfhph.question_interstitial2 import QuestionInterstitial2

def test_input_button_click(driver):
    question_inter2 = QuestionInterstitial2(driver)
    question_inter2.open_interstitial2()
    question_inter2.next_button_click()