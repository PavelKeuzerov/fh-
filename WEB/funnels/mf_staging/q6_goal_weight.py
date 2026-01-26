from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q6_goal_weight(BasePage):
    GOAL_WEIGHT_INPUT = "#goal-weight"

    def __init__(self, page: Page):
        super().__init__(page)

    def enter_goal_weight(self, weight: str, timeout: int = 15000):
        self.safe_wait_for_selector(self.GOAL_WEIGHT_INPUT)
        self.page.wait_for_timeout(300)

        weight_elem = self.page.locator(self.GOAL_WEIGHT_INPUT)
        weight_elem.wait_for(state="visible", timeout=timeout)
        weight_elem.wait_for(state="attached", timeout=timeout)
        weight_elem.evaluate("el => el.scrollIntoView({ block: 'center' })")
        self.page.wait_for_timeout(100)

        weight_elem.click(force=True)
        self.page.wait_for_timeout(100)
        weight_elem.fill("")
        self.page.wait_for_timeout(100)
        for ch in weight:
            weight_elem.type(ch, delay=120)
        weight_elem.evaluate(
            "el => el.dispatchEvent(new Event('input', { bubbles: true }))"
        )
        weight_elem.evaluate(
            "el => el.dispatchEvent(new Event('change', { bubbles: true }))"
        )
        weight_elem.evaluate("el => el.blur()")
        self.page.wait_for_timeout(200)

        return self

