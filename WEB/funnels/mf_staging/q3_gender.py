from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q3_gender(BasePage):
    CHOICE_FEMALE = 'label[for="choice-0"]'
    CHOICE_MALE = 'label[for="choice-1"]'
    CHOICE_PREFER_NOT = 'label[for="choice-2"]'

    URL = "https://funnel-staging.fh.co/funnel/gender"

    def __init__(self, page: Page):
        super().__init__(page)

    def open_q3(self):
        self.page.goto(self.URL)
        print(f"🌐 Открыта страница Q3: {self.URL}")

    def choice_female(self):
        self.safe_wait_for_selector(self.CHOICE_FEMALE)
        self.safe_click(self.CHOICE_FEMALE)
        print("✅ Выбран вариант 'Female'")

    def choice_male(self):
        self.safe_wait_for_selector(self.CHOICE_MALE)
        self.safe_click(self.CHOICE_MALE)
        print("✅ Выбран вариант 'Male'")

    def choice_prefer_not(self):
        self.safe_wait_for_selector(self.CHOICE_PREFER_NOT)
        self.safe_click(self.CHOICE_PREFER_NOT)
        print("✅ Выбран вариант 'I prefer not to answer'")