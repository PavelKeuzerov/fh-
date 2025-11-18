from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q12_nausea(BasePage):
    # Варианты ответов
    YES = "yes"
    NO = "no"
    NOT_SURE = "i_am_not_sure"

    def __init__(self, page: Page):
        super().__init__(page)

    def select_nausea_impact(self, value: str):
        """Выбирает ответ на вопрос про то, повлияет ли лёгкая тошнота на продолжение приёма лекарства"""
        label = self.page.locator(f'label:has(input[value="{value}"])')
        self.safe_wait_for_selector(f'label:has(input[value="{value}"])')
        label.click()
        print(f"✅ Выбран вариант по влиянию тошноты: {value}")