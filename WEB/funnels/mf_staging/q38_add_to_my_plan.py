from WEB.funnels.base_page import BasePage
from playwright.sync_api import expect

class Q38_AddToMyPlan(BasePage):

    BUTTON_ADD_PLAN = "button[data-testid='FHButton'] >> text=/add to my plan/i"
    NO_THANKS_3_MONTH_SELECTOR = "a:has-text(\"No, thanks I'll pay for 3-month bundle\")"
    START_1_MONTH_PLAN = "button[data-testid='FHButton']"
    SKIP_AND_FINISH_ACCOUNT = "a:has-text('Skip and finish setting up account')"
    CONTINUE_ORIGINAL_ORDER = "button[data-testid='FHButton'] >> text=/Continue with original order/i"

    PLAN_SELECTOR_MAP = {
        "Button add plan": BUTTON_ADD_PLAN,
        "No Thanks 3 Month Selector": NO_THANKS_3_MONTH_SELECTOR,
        "Start 1 Month Plan": START_1_MONTH_PLAN,
        "Skip and Finish Account": SKIP_AND_FINISH_ACCOUNT,
        "Continue Original Order": CONTINUE_ORIGINAL_ORDER
    }

    def __init__(self, page):
        super().__init__(page)

    def wait_for_page(self):
        self.page.wait_for_url("**/order/**", timeout=60000)
        return self

    def select_plan(self, plan_name: str):
        selector = self.PLAN_SELECTOR_MAP[plan_name]
        btn = self.page.locator(selector)
        btn.first.scroll_into_view_if_needed()
        expect(btn.first).to_be_visible(timeout=15000)
        btn.first.click(force=True)
        return self

    def continue_original_order(self):
        btn = self.page.locator(self.CONTINUE_ORIGINAL_ORDER)
        btn.first.scroll_into_view_if_needed()
        expect(btn.first).to_be_visible(timeout=15000)
        btn.first.click(force=True)
        return self

    def wait_for_next_page(self):
        self.page.wait_for_url("**/account**", timeout=60000)
        return self






