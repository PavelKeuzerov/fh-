from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q40_ResultsPlanChoicePill(BasePage):
    PLAN_UI_MAP = {
        "3 Month Program": "//button[@role='radio'][.//p[normalize-space()='3 Month Program']]",
        "Monthly": "//button[@role='radio'][.//p[normalize-space()='Monthly']]",
    }

    def __init__(self, page: Page):
        super().__init__(page)
        self.selected_plan: str | None = None

    def select_plan(self, plan_name: str):
        xpath = self.PLAN_UI_MAP.get(plan_name)
        assert xpath, f"Unknown plan: {plan_name}"

        locator = self.page.locator(f"xpath={xpath}")
        locator.wait_for(state="visible", timeout=15000)
        locator.scroll_into_view_if_needed()
        locator.click()
        self.selected_plan = plan_name
        return self

    def continue_to_checkout(self):
        button = self.page.get_by_role("button", name="Continue to Checkout")
        button.wait_for(state="visible", timeout=15000)
        button.scroll_into_view_if_needed()
        button.click()
        return self
