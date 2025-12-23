from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage


class Q40_ResultsPlanChoiceInj(BasePage):

    PLAN_UI_MAP = {
        "3 Month Program": "12 week plan",
        "Monthly": "4 week plan",
        "6 Month Program": "6 month plan",
        "12 Month Program": "12 month plan",
    }

    def __init__(self, page: Page):
        super().__init__(page)

    def select_plan(self, plan_name: str):
        ui_plan = self.PLAN_UI_MAP.get(plan_name, plan_name)

        selector = f'button[role="radio"]:has-text("{ui_plan}")'
        self.safe_wait_for_selector(selector, timeout=15000)

        card = self.page.locator(selector)
        card.scroll_into_view_if_needed()
        card.click()

        card.wait_for(state="attached")
        assert card.get_attribute("aria-checked") == "true", \
            f"❌ План '{ui_plan}' не выбран"

        print(f"✅ Выбран план: {plan_name} → UI: {ui_plan}")
        return self

    def continue_to_checkout(self):
        button = self.page.get_by_role("button", name="Continue to Checkout")
        button.wait_for(state="visible", timeout=15000)
        button.scroll_into_view_if_needed()
        button.click()

        print("➡️ Нажата кнопка Continue to Checkout")
        return self
