from WEB.funnels.pr27nfhph.question_interstitial1 import QuestionInterstitial1

def test_input_button_click(driver):
    question_inter1 = QuestionInterstitial1(driver)
    question_inter1.open_interstitial1()
    question_inter1.next_button_click()