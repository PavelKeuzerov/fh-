import allure
from WEB.funnels.locators import Common
from WEB.funnels.pr27nfhph.question1 import Question1
from WEB.funnels.pr27nfhph.question_gender import QuestionGender
from WEB.funnels.pr27nfhph.question_date_birth import QuestionDateBirth
from WEB.funnels.pr27nfhph.question_interstitial0 import QuestionInterstitial0
from WEB.funnels.pr27nfhph.question2 import Question2
from WEB.funnels.pr27nfhph.question_heigh_weight import QuestionHeightWeight
from WEB.funnels.pr27nfhph.question_perfect_weight  import QuestionPerfectWeight
from WEB.funnels.pr27nfhph.question_interstitial1 import QuestionInterstitial1
# from WEB.funnels.pr27nfhph.question_interstitial2 import QuestionInterstitial2
# # from WEB.funnels.pr27nfhph.question3 import Question3
# # from WEB.funnels.pr27nfhph.question4 import Question4
# # from WEB.funnels.pr27nfhph.question5 import Question5
# # from WEB.funnels.pr27nfhph.question6 import Question6
# # from WEB.funnels.pr27nfhph.question7 import Question7
# # from WEB.funnels.pr27nfhph.question8 import Question8
# # from WEB.funnels.pr27nfhph.question9 import Question9
# # from WEB.funnels.pr27nfhph.question10 import Question10
# # from WEB.funnels.pr27nfhph.question11 import Question11
# # from WEB.funnels.pr27nfhph.question12 import Question12
# # from WEB.funnels.pr27nfhph.question13 import Question13
# # from WEB.funnels.pr27nfhph.question_interstitial5 import QuestionInterstitial5

@allure.epic("PR27 Funnel")
@allure.feature("End-to-End Questionnaire")
@allure.story("Complete first three steps of the funnel")
@allure.title("E2E: Answer Q1, Gender, and Date of Birth")
def test_fill_questionnaire(page):
    with allure.step("Step 1: Answer first question"):
        Question1(page).answer_first_option()

    with allure.step("Step 2: Select gender as Male"):
        QuestionGender(page).answer_male()

    with allure.step("Step 3: Input date of birth"):
        QuestionDateBirth(page).input_dp()

    with allure.step("Step 4: Click Next to proceed"):
        Common.click_next(page)

    QuestionInterstitial0(page).next_button_click()
    Question2(page).open_q2()
    Question2(page).click_pear_shape()
    QuestionHeightWeight(page).open_hw()
    QuestionHeightWeight(page).input_height_and_weight()
    QuestionHeightWeight(page).next_button_click()
    QuestionPerfectWeight(page).input_perfect_weight()
    QuestionPerfectWeight(page).next_button_click()
    QuestionInterstitial1(page).next_button_click()
    # QuestionInterstitial2(driver).next_button_click()
    # Question3(driver).click_first_no()
    # Question4(driver).click_option_no()
    # Question5(driver).click_allergies_no()
    # Question6(driver).click_know_never()
    # QuestionInterstitial2(driver).next_button_click()
    # QuestionInterstitial2(driver).next_button_click()
    # Question7(driver).click_comfortable()
    # Question8(driver).click_muscle_maintain()
    # Question9(driver).click_side_effects_not_concerned()
    # Question10(driver).click_nausea_no()
    # Question11(driver).click_improve_overall_health()
    # Question11(driver).next_button_click()
    # Question12(driver).click_diabetes_type_2_no()
    # Question13(driver).click_comorbidity_none()
    # QuestionInterstitial5(driver).next_button_click()


