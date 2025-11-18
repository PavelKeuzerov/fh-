from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q11_side_effects(BasePage):
    # Варианты ответов
    NOT_CONCERNED = "not_concerned_at_all"
    SOMEWHAT_CONCERNED = "somewhat_concerned"
    VERY_CONCERNED = "very_concerned"

    def __init__(self, page: Page):
        super().__init__(page)

    def select_concern_level(self, value: str):
        """Выбирает уровень беспокойства по возможным побочным эффектам"""
        label = self.page.locator(f'label:has(input[value="{value}"])')
        self.safe_wait_for_selector(f'label:has(input[value="{value}"])')
        label.click()
        print(f"✅ Выбран уровень беспокойства: {value}")