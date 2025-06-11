
from WEB.funnels.pr27nfhph.question_gender import QuestionGender
from WEB.funnels.pr27nfhph.question1 import Question1
from WEB.funnels.pr27nfhph.question_date_birth import QuestionDateBirth
from WEB.funnels.pr27nfhph.question_interstitial0 import QuestionInterstitial0
from WEB.funnels.pr27nfhph.question2 import Question2
from WEB.funnels.pr27nfhph.question_heigh_weight import QuestionHeightWeight
from WEB.funnels.pr27nfhph.question_perfect_weight  import QuestionPerfectWeight
from WEB.funnels.pr27nfhph.question_interstitial1 import QuestionInterstitial1
from WEB.funnels.pr27nfhph.question_interstitial2 import QuestionInterstitial2


def test_fill_questionnaire(driver):
    Question1(driver).answer_first_option()
    QuestionGender(driver).answer_male()
    QuestionDateBirth(driver).input_dp()
    QuestionDateBirth(driver).next_button_click()
    QuestionInterstitial0(driver).next_button_click()
    Question2(driver).click_pear_shape()
    QuestionHeightWeight(driver).input_height_and_weight()
    # QuestionHeightWeight(driver).input_weight()
    QuestionHeightWeight(driver).next_button_click()
    QuestionPerfectWeight(driver).input_perfect_weight()
    QuestionPerfectWeight(driver).next_button_click()
    QuestionInterstitial1(driver).next_button_click()
    QuestionInterstitial2(driver).next_button_click()



