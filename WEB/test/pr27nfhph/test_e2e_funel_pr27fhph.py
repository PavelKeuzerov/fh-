from WEB.funnels.pr27nfhph.question_gender import QuestionGender
from WEB.funnels.pr27nfhph.question1 import Question1
from WEB.funnels.pr27nfhph.question_date_birth import QuestionDateBirth
from WEB.funnels.pr27nfhph.question_interstitial0 import QuestionInterstitial0
from WEB.funnels.pr27nfhph.question2 import Question2
from WEB.funnels.pr27nfhph.question_heigh_weight import QuestionHeightWeight
from WEB.funnels.pr27nfhph.question_perfect_weight  import QuestionPerfectWeight
from WEB.funnels.pr27nfhph.question_interstitial1 import QuestionInterstitial1
from WEB.funnels.pr27nfhph.question_interstitial2 import QuestionInterstitial2
from WEB.funnels.pr27nfhph.question3 import Question3
from WEB.funnels.pr27nfhph.question4 import Question4
from WEB.funnels.pr27nfhph.question5 import Question5
from WEB.funnels.pr27nfhph.question6 import Question6
from WEB.funnels.pr27nfhph.question7 import Question7
from WEB.funnels.pr27nfhph.question8 import Question8
from WEB.funnels.pr27nfhph.question9 import Question9
from WEB.funnels.pr27nfhph.question10 import Question10
from WEB.funnels.pr27nfhph.question11 import Question11
from WEB.funnels.pr27nfhph.question12 import Question12
from WEB.funnels.pr27nfhph.question13 import Question13
from WEB.funnels.pr27nfhph.question_interstitial5 import QuestionInterstitial5

def test_fill_questionnaire(driver):
    Question1(driver).answer_first_option()
    QuestionGender(driver).answer_male()
    QuestionDateBirth(driver).input_dp()
    QuestionDateBirth(driver).next_button_click()
    QuestionInterstitial0(driver).next_button_click()
    Question2(driver).click_pear_shape()
    QuestionHeightWeight(driver).input_height_and_weight()
    QuestionHeightWeight(driver).next_button_click()
    QuestionPerfectWeight(driver).input_perfect_weight()
    QuestionPerfectWeight(driver).next_button_click()
    QuestionInterstitial1(driver).next_button_click()
    QuestionInterstitial2(driver).next_button_click()
    Question3(driver).click_first_no()
    Question4(driver).click_option_no()
    Question5(driver).click_allergies_no()
    Question6(driver).click_know_never()
    QuestionInterstitial2(driver).next_button_click()
    QuestionInterstitial2(driver).next_button_click()
    Question7(driver).click_comfortable()
    Question8(driver).click_muscle_maintain()
    Question9(driver).click_side_effects_not_concerned()
    Question10(driver).click_nausea_no()
    Question11(driver).click_improve_overall_health()
    Question11(driver).next_button_click()
    Question12(driver).click_diabetes_type_2_no()
    Question13(driver).click_comorbidity_none()
    QuestionInterstitial5(driver).next_button_click()


