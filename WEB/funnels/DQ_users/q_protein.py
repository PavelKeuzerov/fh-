from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage


class Q_Protein(BasePage):
    EXPECTED_URL = "/nutrition/protein"
    FORM = "form#survey-form"

    CHOICE_CHICKEN = 'label:has-text("Chicken or turkey")'
    CHOICE_STEAK = 'label:has-text("Steak and beef")'
    CHOICE_PORK = 'label:has-text("Pork")'
    CHOICE_EGGS = 'label:has-text("Eggs")'
    CHOICE_NUTS = 'label:has-text("Nuts")'
    CHOICE_FISH = 'label:has-text("Fish")'
    CHOICE_SHELLFISH = 'label:has-text("Shellfish")'
    CHOICE_VEGAN = 'label:has-text("Other vegan sources")'

    def __init__(self, page: Page):
        super().__init__(page)

    def open_q_protein(self):
        self.wait_for_url_part(self.EXPECTED_URL)
        self.safe_wait_for_selector(self.FORM, timeout=10000)

    def choose_option(self, option_locator: str):
        self.safe_click(option_locator)
