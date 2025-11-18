import time
from playwright.sync_api import Page

class Q36_Payment:
    def __init__(self, page: Page):
        self.page = page
        self.card_iframe_id = "number"
        self.expiry_iframe_id = "expiryDate"
        self.cvc_iframe_id = "securityCode"
        self.pay_button_selector = "button[data-testid='FHButton']"

    def wait_for_gr4vy_fields(self, timeout=60000):
        """Ждём появления всех Gr4vy полей и возвращаем их локаторы"""
        start_time = time.time()
        while True:
            try:
                # Берём первый input в каждом iframe
                card_input = self.page.frame_locator(f"iframe#{self.card_iframe_id}").locator("input").first
                expiry_input = self.page.frame_locator(f"iframe#{self.expiry_iframe_id}").locator("input").first
                cvc_input = self.page.frame_locator(f"iframe#{self.cvc_iframe_id}").locator("input").first

                # Ждём видимости каждого поля
                card_input.wait_for(state="visible", timeout=5000)
                expiry_input.wait_for(state="visible", timeout=5000)
                cvc_input.wait_for(state="visible", timeout=5000)

                return card_input, expiry_input, cvc_input
            except Exception:
                if time.time() - start_time > timeout / 1000:
                    raise Exception("❌ Не удалось найти Gr4vy поля карты")
                time.sleep(0.5)

    def fill_card(self, card_number: str, expiry: str, cvc: str):
        card_input, expiry_input, cvc_input = self.wait_for_gr4vy_fields()

        card_input.fill(card_number)
        expiry_input.fill(expiry)
        cvc_input.fill(cvc)

        return self

    def pay_now(self):
        self.page.locator(self.pay_button_selector).click()
        return self
