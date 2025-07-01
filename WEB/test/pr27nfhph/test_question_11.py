from WEB.funnels.pr27nfhph.question11 import Question11

def test_improve_overall_health(driver):
    question11 = Question11(driver)
    question11.open_q11()
    question11.click_improve_overall_health()

def test_improve_mood(driver):
    question11 = Question11(driver)
    question11.open_q11()
    question11.click_improve_mood()

def test_improve_energy_levels(driver):
    question11 = Question11(driver)
    question11.open_q11()
    question11.click_improve_energy_levels()