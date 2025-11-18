from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q6_goal_weight(BasePage):
    GOAL_WEIGHT_INPUT = "#goal-weight"

    def __init__(self, page: Page):
        super().__init__(page)

    def enter_goal_weight(self, weight: str = "180"):
        # Ждём появления поля
        self.safe_wait_for_selector(self.GOAL_WEIGHT_INPUT)
        weight_elem = self.page.locator(self.GOAL_WEIGHT_INPUT)

        # Вводим вес
        weight_elem.click()
        weight_elem.fill("")
        weight_elem.type(weight)

        # Генерируем события input/change/blur для активации JS
        weight_elem.evaluate("el => el.dispatchEvent(new Event('input', { bubbles: true }))")
        weight_elem.evaluate("el => el.dispatchEvent(new Event('change', { bubbles: true }))")
        weight_elem.evaluate("el => el.blur()")

        print(f"✅ Введён Goal Weight: {weight}")