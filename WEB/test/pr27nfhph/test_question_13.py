from WEB.funnels.pr27nfhph.question13 import Question13

def test_improve_mood(driver):
    question13 = Question13(driver)
    question13.open_q13()
    question13.click_improve_mood()

def test_comorbidity_none(driver):
    question13 = Question13(driver)
    question13.open_q13()
    question13.click_comorbidity_none()

def test_comorbidity_gallbladder(driver):
    question13 = Question13(driver)
    question13.open_q13()
    question13.click_comorbidity_gallbladder()