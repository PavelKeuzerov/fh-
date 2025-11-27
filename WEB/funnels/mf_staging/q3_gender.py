from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q3_gender(BasePage):
    CHOICE_FEMALE = 'label[for="choice-0"]'
    CHOICE_MALE = 'label[for="choice-1"]'
    CHOICE_PREFER_NOT = 'label[for="choice-2"]'

    def __init__(self, page: Page):
        super().__init__(page)

    def choose_sex(self, locator: str):
        """Выбираем опцию на странице пола без перехода"""
        self.safe_wait_for_selector(locator)
        self.safe_click(locator)
        print(f"✅ Выбран вариант: {locator}")

