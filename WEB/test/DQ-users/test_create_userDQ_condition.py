import pytest

from WEB.funnels.DQ_users.q_apply_discount import Q_ApplyDiscount
from WEB.funnels.DQ_users.q_breakfast import Q_Breakfast
from WEB.funnels.DQ_users.q_busy import Q_Busy
from WEB.funnels.DQ_users.q_carbs import Q_Carbs
from WEB.funnels.DQ_users.q_eating_disorders import Q_EatingDisorders
from WEB.funnels.DQ_users.q_lunch import Q_Lunch
from WEB.funnels.DQ_users.q_password import Q_Password
from WEB.funnels.DQ_users.q_protein import Q_Protein
from WEB.funnels.DQ_users.q_results_now import Q_ResultsNow
from WEB.funnels.locators import Common
from WEB.funnels.mf_staging.landing_page import LandingPage
from WEB.funnels.mf_staging.q1_goals import Q1_goals
from WEB.funnels.mf_staging.q2_difficult import Q2_difficult
from WEB.funnels.mf_staging.q35_shipping_address import Q35_ShippingAddress
from WEB.funnels.mf_staging.q36_payment import Q36_Payment
from WEB.funnels.mf_staging.q3_gender import Q3_gender
from WEB.funnels.mf_staging.q4_dob import Q4_dob
from WEB.funnels.mf_staging.q5_bmi import Q5_bmi
from WEB.funnels.mf_staging.q6_goal_weight import Q6_goal_weight
from WEB.funnels.mf_staging.q7_state import Q7_state
from WEB.funnels.mf_staging.q8_conditions import Q8_conditions
from utils.test_context import set_test_data

@pytest.mark.dq
def test_completed_quiz_userDQ_lower_bmi(page, request, generate_user_data, results_plan_pill):
    full_name = generate_user_data["full_name"]
    email = generate_user_data["email"]

    LandingPage(page).open_and_go_to_funnel("ol_smd")
    Q1_goals(page).choose(Q1_goals.CHOICE_MAINTAIN_BODY)
    Common.click_next(page)
    Q2_difficult(page).choice_hunger_cravings()
    Common.click_next(page)
    Common.click_next(page)
    Q3_gender(page).choose_sex(Q3_gender.CHOICE_MALE)
    Q4_dob(page).enter_dob("10-10-1998")
    Common.click_next(page)
    Q5_bmi(page).enter_bmi(feet="5", inches="5", weight="222")
    Common.click_next(page)
    Q6_goal_weight(page).enter_goal_weight(weight="190")
    Common.click_next(page)
    Common.click_next(page)
    Q7_state(page).choose_state()
    Common.click_next(page)
    Common.click_next(page)
    Q8_conditions(page).select_condition(Q8_conditions.CURRENTLY_PREGNANT)
    Common.click_next(page)
    Q_Carbs(page).choose_option(Q_Carbs.CHOICE_GREEN_VEGGIES)
    Common.click_next(page)
    Q_Protein(page).choose_option(Q_Protein.CHOICE_CHICKEN)
    Common.click_next(page)
    Q_Busy(page).choose(Q_Busy.CHOICE_USUALLY)
    Q_Breakfast(page).choose_checkbox("Oatmeal")
    Common.click_next(page)
    Q_Lunch(page).choose_checkbox(Q_Lunch.LUNCH_SANDWICHES_WRAPS).choose_checkbox(Q_Lunch.LUNCH_ANY)
    Common.click_next(page)
    Q_EatingDisorders(page).choose_checkbox(Q_EatingDisorders.NONE)
    Q_ResultsNow(page).fill_user_info(
        full_name=full_name,
        email=email,
        phone="+12015550123"
    ) .submit()
    Q_ApplyDiscount(page).apply_discount()
    Q35_ShippingAddress(page) \
        .fill_address("1 First American Way") \
        .fill_optional_fields(city="Santa Ana", state="CA", postal="92707") \
        .submit_address()
    Q36_Payment(page).fill_card(
        card_number="4111111111111111",
        expiry="12/34",
        cvc="123"
    ).pay_now()
    Q_Password(page).wait_for_page().enter_password_and_submit()
    set_test_data(
        request,
        email=email
    )
