from WEB.funnels.mf_staging.q33_userInfo import Q33_UserInfo
from WEB.funnels.mf_staging.q34_order_now import Q34_OrderNow
from WEB.funnels.mf_staging.q35_shipping_address import Q35_ShippingAddress
from WEB.funnels.mf_staging.q36_payment import Q36_Payment
from WEB.funnels.mf_staging.q37_account import Q37_Account

def test_test_quiz(page):
    Q33_UserInfo(page).wait_for_page().fill_user_info(
        full_name="Test AT",
        email="testAT1@test.fh.co",
        phone="+12015550123"
    ).submit().wait_for_results_page()
    Q34_OrderNow(page).wait_for_page().click_order_now().wait_for_next_page()
    Q35_ShippingAddress(page) \
        .fill_address("1 First American Way") \
        .fill_optional_fields(city="Santa Ana", state="CA", postal="92707") \
        .submit_address()
    Q36_Payment(page).fill_card(
        card_number="4111111111111111",
        expiry="12/34",
        cvc="123"
    ).pay_now()
    Q37_Account(page).enter_password_and_submit()



    # -----------------------------
    # Шаг 35 — вводим адрес
    # -----------------------------
    # shipping = Q35_ShippingAddress(page)
    # shipping.fill_address("1 First American Way") \
    #     .fill_optional_fields(city="Santa Ana", state="CA", postal="92707")

    # Нажимаем Continue to Payment
    # shipping.submit_address()

    # -----------------------------
    # Шаг 36 — вводим карту
    # -----------------------------
    # payment = Q36_Payment(page)
    # payment.fill_card(
    #     card_number="4111111111111111",
    #     expiry="12/34",
    #     cvc="123"
    # ).pay_now()