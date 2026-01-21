from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage


class Q_Busy(BasePage):
    EXPECTED_URL_PART = "/nutrition/nausea"
    FORM = "form#survey-form"

    CHOICE_EXTREMELY = 'label:has-text("Extremely busy")'
    CHOICE_USUALLY = 'label:has-text("Usually busy")'
    CHOICE_NOT_TOO = 'label:has-text("Not too busy")'
    CHOICE_OPEN = 'label:has-text("I am open and flexible")'

    def __init__(self, page: Page):
        super().__init__(page)

    def choose(self, option_locator: str):
        self.safe_click(option_locator)
