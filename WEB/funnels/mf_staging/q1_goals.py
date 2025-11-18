from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q1_goals(BasePage):

    URL = "https://funnel-staging.fh.co/funnel/achieve"
    CHOICE_ALL_OF_THE_ABOVE = 'label[for="all_of_the_above"]'

    def __init__(self, page: Page):
        super().__init__(page)

    def open_q1(self):
        self.page.goto(self.URL)
        self.safe_wait_for_selector(self.CHOICE_ALL_OF_THE_ABOVE, timeout=10000)
        print(f"🌐 Открыта страница Q1: {self.URL}")

    # Выбор варианта "All of the above"
    def choice_all_the_above(self):
        self.open_q1()
        self.safe_click(self.CHOICE_ALL_OF_THE_ABOVE)
        print("✅ Выбран вариант 'All of the above'")




