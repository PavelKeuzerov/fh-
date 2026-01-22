from WEB.funnels.locators import Common
from WEB.funnels.mf_staging.landing_page import LandingPage
from WEB.funnels.mf_staging.q1_goals import Q1_goals
from WEB.funnels.mf_staging.q23_blood_pressure import Q23_BloodPressure
from WEB.funnels.mf_staging.q24_heart_rate import Q24_HeartRate
from WEB.funnels.mf_staging.q25_men2 import Q25_Men2
from WEB.funnels.mf_staging.q26_current_medications import Q26_CurrentMedications
from WEB.funnels.mf_staging.q27_medication_allergies import Q27_MedicationAllergies
from WEB.funnels.mf_staging.q32_progress import Q32_Progress
from WEB.funnels.mf_staging.q33_userInfo import Q33_UserInfo
from WEB.funnels.mf_staging.q35_shipping_address import Q35_ShippingAddress
from WEB.funnels.mf_staging.q36_payment import Q36_Payment
from WEB.funnels.mf_staging.q3_gender import Q3_gender
from WEB.funnels.mf_staging.q41_appointment import Q41_Appointment
from WEB.funnels.mf_staging.q4_dob import Q4_dob
from WEB.funnels.mf_staging.q5_bmi import Q5_bmi
from WEB.funnels.mf_staging.q6_goal_weight import Q6_goal_weight
from WEB.funnels.mf_staging.q7_state import Q7_state
from WEB.funnels.mf_staging.q8_conditions import Q8_conditions
from WEB.funnels.mf_staging.q15_comorbidity import Q15_comorbidity
from WEB.funnels.mf_staging.q16_type2_diabetes import Q16_type2_diabetes
from WEB.funnels.mf_staging.q17_health_condition import Q17_HealthConditions
from WEB.funnels.mf_staging.q18_heart_disease import Q18_HeartDisease
from WEB.funnels.mf_staging.q19_mental_well_being import Q19_MentalWellBeing
from WEB.funnels.mf_staging.q20_depression import Q20_Depression
from WEB.funnels.mf_staging.q21_bariatric_surgery import Q21_BariatricSurgery
from WEB.funnels.mf_staging.q22_weight_change import Q22_WeightChange
from WEB.funnels.mf_staging.q37_account import Q37_Account
from WEB.funnels.mf_staging.q38_add_to_my_plan import Q38_AddToMyPlan
from WEB.funnels.mf_staging.q39_results_med_choice_tirz_OL import Q39_ResultsMedChoiceTirzOL
from WEB.funnels.mf_staging.q40_results_plan_choice_inj import Q40_ResultsPlanChoiceInj
from utils.test_context import set_test_data


def test_completed_quiz(page, request, generate_user_data, results_plan_pill):
    full_name = generate_user_data["full_name"]
    email = generate_user_data["email"]
    phone = "+12015550123"

    LandingPage(page).open_and_go_to_funnel("ol_brand")
    Q1_goals(page).choose(Q1_goals.CHOICE_MAINTAIN_BODY)
    Common.click_next(page)
    Common.click_next(page)
    Q3_gender(page).choose_sex(Q3_gender.CHOICE_MALE)
    Q4_dob(page).enter_dob("11-11-1987")
    Common.click_next(page)
    Q5_bmi(page).enter_bmi(feet="5", inches="5", weight="222")
    Common.click_next(page)
    Q6_goal_weight(page).enter_goal_weight(weight="180")
    Common.click_next(page)
    Common.click_next(page)
    Q7_state(page).choose_state()
    Common.click_next(page)
    Common.click_next(page)
    Common.click_next(page)
    Q8_conditions(page).select_condition(Q8_conditions.NONE)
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
    Q32_Progress(page).wait_for_completion().wait_for_next_page()
    Q33_UserInfo(page).wait_for_page().fill_user_info(
        full_name=full_name,
        email=email,
        phone=phone
    ).submit().wait_for_results_page()
    med_page = Q39_ResultsMedChoiceTirzOL(page)
    med_page.select_medication(Q39_ResultsMedChoiceTirzOL.TIRZEPATIDE).click_next()
    plan_page = Q40_ResultsPlanChoiceInj(page)
    plan_page.select_plan("6 Month Program").continue_to_checkout()
    Q35_ShippingAddress(page) \
        .fill_address("1 First American Way") \
        .fill_optional_fields(city="Santa Ana", state="CA", postal="92707") \
        .submit_address()
    Q36_Payment(page).fill_card(
        card_number="4111111111111111",
        expiry="12/34",
        cvc="123"
    ).pay_now()
    Q38_AddToMyPlan(page).wait_for_page().select_plan("Skip and Finish Account").continue_original_order().wait_for_next_page()
    Q37_Account(page).enter_password_and_submit()
    appointment_page = Q41_Appointment(page)
    appointment_page.reserve_first_available_time()
    set_test_data(
        request,
        email=email,
        meds=getattr(med_page, "selected_med", None),
        plan=getattr(plan_page, "selected_plan", None),
        appointment_time=getattr(appointment_page, "selected_appointment_time", None),
    )

