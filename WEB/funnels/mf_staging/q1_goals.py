from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q1_goals(BasePage):

    # URL = "https://funnel-staging.fh.co/funnel/achieve"

    CHOICE_LOSE_WEIGHT = 'label[for="lose_weight_or_treat_diabetes"]'
    CHOICE_GAIN_MUSCLE = 'label[for="gain_weight_and_muscle"]'
    CHOICE_MAINTAIN_BODY = 'label[for="maintain_current_body"]'
    CHOICE_ALL_OF_THE_ABOVE = 'label[for="all_of_the_above"]'

    def __init__(self, page: Page):
        super().__init__(page)

    def open_q1(self):
        # self.page.goto(self.URL)
        self.safe_wait_for_selector(self.CHOICE_ALL_OF_THE_ABOVE, timeout=10000)
        current_url = self.page.url
        print(f"✅ Пользователь на  энтрипоинте: {current_url}")

    def choose(self, locator: str):
        self.open_q1()
        self.safe_click(locator)
        print(f"✅ Выбран вариант: {locator}")




