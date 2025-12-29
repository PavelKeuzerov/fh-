from playwright.sync_api import sync_playwright

# --- Импорт всех страниц ---
from WEB.funnels.locators import Common
from WEB.funnels.mf_staging.q1_goals import Q1_goals
from WEB.funnels.mf_staging.q2_difficult import Q2_difficult
from WEB.funnels.mf_staging.q38_add_to_my_plan import Q38_AddToMyPlan
from WEB.funnels.mf_staging.q39_results_med_choice_tirz_OL import Q39_ResultsMedChoiceTirzOL
from WEB.funnels.mf_staging.q3_gender import Q3_gender
from WEB.funnels.mf_staging.q40_results_plan_choice_inj import Q40_ResultsPlanChoiceInj
from WEB.funnels.mf_staging.q4_dob import Q4_dob
from WEB.funnels.mf_staging.q5_bmi import Q5_bmi
from WEB.funnels.mf_staging.q6_goal_weight import Q6_goal_weight
from WEB.funnels.mf_staging.q7_state import Q7_state
from WEB.funnels.mf_staging.q8_conditions import Q8_conditions
from WEB.funnels.mf_staging.q9_needles import Q9_needles
from WEB.funnels.mf_staging.q10_muscle_goal import Q10_muscle_goal
from WEB.funnels.mf_staging.q11_side_effects import Q11_side_effects
from WEB.funnels.mf_staging.q12_nausea import Q12_nausea
from WEB.funnels.mf_staging.q13_improve import Q13_improve
from WEB.funnels.mf_staging.q14_med_choice import Q14_med_choice
from WEB.funnels.mf_staging.q15_comorbidity import Q15_comorbidity
from WEB.funnels.mf_staging.q16_type2_diabetes import Q16_type2_diabetes
from WEB.funnels.mf_staging.q17_health_condition import Q17_HealthConditions
from WEB.funnels.mf_staging.q18_heart_disease import Q18_HeartDisease
from WEB.funnels.mf_staging.q19_mental_well_being import Q19_MentalWellBeing
from WEB.funnels.mf_staging.q20_depression import Q20_Depression
from WEB.funnels.mf_staging.q21_bariatric_surgery import Q21_BariatricSurgery
from WEB.funnels.mf_staging.q22_weight_change import Q22_WeightChange
from WEB.funnels.mf_staging.interstitial_reasons_page import InterstitialReasonsPage
from WEB.funnels.mf_staging.q23_blood_pressure import Q23_BloodPressure
from WEB.funnels.mf_staging.q24_heart_rate import Q24_HeartRate
from WEB.funnels.mf_staging.q25_men2 import Q25_Men2
from WEB.funnels.mf_staging.q26_current_medications import Q26_CurrentMedications
from WEB.funnels.mf_staging.q27_medication_allergies import Q27_MedicationAllergies
from WEB.funnels.mf_staging.q28_hear_about_us import Q28_HearAboutUs
from WEB.funnels.mf_staging.q29_most_excited import Q29_MostExcited
from WEB.funnels.mf_staging.q30_pace import Q30_Pace
from WEB.funnels.mf_staging.q31_pace_confirmation import Q31_PaceConfirmation
from WEB.funnels.mf_staging.q32_progress import Q32_Progress
from WEB.funnels.mf_staging.q33_userInfo import Q33_UserInfo
from WEB.funnels.mf_staging.q34_order_now import Q34_OrderNow
from WEB.funnels.mf_staging.q35_shipping_address import Q35_ShippingAddress
from WEB.funnels.mf_staging.q36_payment import Q36_Payment
from WEB.funnels.mf_staging.q37_account import Q37_Account


def get_user_info():
    full_name = input("Введите ваше полное имя: ")
    email = input("Введите ваш email: ")
    return {"full_name": full_name, "email": email}

def get_med_choice():
    print("\nВыберите медикамент для Q14:")
    print("1 — GLP1_INJECTION")
    print("2 — GLP1_GIP_PILL")
    print("3 — GLP1_PILL")

    value = input("Введите цифру (1–3): ").strip()

    mapping = {
        "1": Q14_med_choice.GLP1_INJECTION,
        "2": Q14_med_choice.GLP1_GIP_PILL,
        "3": Q14_med_choice.GLP1_PILL,
    }

    if value not in mapping:
        print("⚠️ Неверный ввод — по умолчанию выбран GLP1_INJECTION")
        return Q14_med_choice.GLP1_INJECTION

    choice = mapping[value]
    print(f"✅ Вы выбрали: {choice}")
    return choice

def test_completed_quiz(page, user_info, med_choice):
    full_name = user_info["full_name"]
    email = user_info["email"]

    Q1_goals(page).choose(Q1_goals.CHOICE_MAINTAIN_BODY)
    Common.click_next(page)
    Q2_difficult(page).choice_hunger_cravings()
    Common.click_next(page)
    Q3_gender(page).choose_sex(Q3_gender.CHOICE_MALE)
    Q4_dob(page).enter_dob()
    Common.click_next(page)
    Q5_bmi(page).enter_bmi()
    Common.click_next(page)
    Q6_goal_weight(page).enter_goal_weight()
    Common.click_next(page)
    Common.click_next(page)
    Q7_state(page).choose_state()
    Common.click_next(page)
    Common.click_next(page)
    Q8_conditions(page).select_condition(Q8_conditions.NONE)
    Q9_needles(page).select_comfort_level(Q9_needles.EXTREMELY_COMFORTABLE)
    Q10_muscle_goal(page).select_goal(Q10_muscle_goal.BUILD_STRENGTH_AND_MUSCLE)
    Q11_side_effects(page).select_concern_level(Q11_side_effects.NOT_CONCERNED)
    Q12_nausea(page).select_nausea_impact(Q12_nausea.NO)
    Q13_improve(page).select_improvements(Q13_improve.SLEEP)
    Common.click_next(page)
    Q14_med_choice(page).select_medication(med_choice)
    Common.click_next(page)
    Q15_comorbidity(page).select_comorbidity([Q15_comorbidity.NONE])
    Q16_type2_diabetes(page).select_option(Q16_type2_diabetes.NO)
    Q17_HealthConditions(page).select_health_conditions([Q17_HealthConditions.NONE])
    Q18_HeartDisease(page).select_history(Q18_HeartDisease.NO_HISTORY)
    Q19_MentalWellBeing(page).select_one_frequency(Q19_MentalWellBeing.SEVERAL_DAYS)
    Q20_Depression(page).wait_for_url_part("depression").select_frequency("not_at_all")
    Q21_BariatricSurgery(page).wait_for_url_part("bariatric-gastric-surgery").select_surgery("not_at_all")
    Q22_WeightChange(page).wait_for_url_part("weight-change").select_change("not_at_all")
    Common.click_next(page)
    Q23_BloodPressure(page).wait_for_page().select_option("normal")
    Q24_HeartRate(page).wait_for_page().select_option("normal_60_100")
    Q25_Men2(page).wait_for_page("men2").select_option("no")
    Q26_CurrentMedications(page).wait_for_page("current-medications").select_option("no")
    Q27_MedicationAllergies(page).wait_for_page("med-allergies").select_option("no")
    Q28_HearAboutUs(page).wait_for_page("hear-about-us").select_option("doctor")
    Q29_MostExcited(page).wait_for_page("most-excited").select_options("lowest_price")
    Common.click_next(page)
    Q30_Pace(page).wait_for_page().select_option("Slow and steady wins the race")
    Q31_PaceConfirmation(page).wait_for_page().select_option("yes_amazing")
    Common.click_next(page)
    Q32_Progress(page).wait_for_completion().wait_for_next_page()
    Q33_UserInfo(page).wait_for_page().fill_user_info(
        full_name=full_name,
        email=email,
        phone="+12015550123"
    ).submit().wait_for_results_page()
    Q40_ResultsPlanChoiceInj(page).select_plan("3 Month Program").continue_to_checkout()
    Q35_ShippingAddress(page)\
        .fill_address("1 First American Way")\
        .fill_optional_fields(city="Santa Ana", state="CA", postal="92707")\
        .submit_address()
    Q36_Payment(page).fill_card(
        card_number="4111111111111111",
        expiry="12/34",
        cvc="123"
    ).pay_now()
    Q37_Account(page).enter_password_and_submit()

    print(f"🔹 Ваш email: {email}")


def main():
    user_info = get_user_info()
    med_choice = get_med_choice()

    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            headless=True
        )
        page = browser.new_page()
        test_completed_quiz(page, user_info, med_choice)
        browser.close()

if __name__ == "__main__":
    main()
