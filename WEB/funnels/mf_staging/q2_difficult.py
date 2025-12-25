from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage
from WEB.funnels.locators import Common

class Q2_difficult(BasePage):

    CHOICE_HUNGER_CRAVINGS = 'label[for="Dealing with hunger/cravings"]'

    def __init__(self, page: Page):
        super().__init__(page)

    def open_q2(self):
        self.safe_wait_for_selector(self.CHOICE_HUNGER_CRAVINGS, timeout=10000)

    def choice_hunger_cravings(self):
        self.safe_click(self.CHOICE_HUNGER_CRAVINGS)
        Common.click_next(self.page)