from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage


from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage


class Q_Carbs(BasePage):
    EXPECTED_URL = "/nutrition/carbs"
    FORM = "form#survey-form"

    CHOICE_BEANS = 'label:has-text("Beans or lentils")'
    CHOICE_GREEN_VEGGIES = 'label:has-text("Green veggies")'
    CHOICE_GARDEN_VEGGIES = 'label:has-text("Garden veggies")'
    CHOICE_OATS = 'label:has-text("Oats and grains")'
    CHOICE_PASTAS = 'label:has-text("Pastas")'
    CHOICE_BREADS = 'label:has-text("Breads")'
    CHOICE_POTATOES = 'label:has-text("Potatoes and yams")'

    def __init__(self, page: Page):
        super().__init__(page)

    def open_q_carbs(self):
        self.wait_for_url_part(self.EXPECTED_URL)
        self.safe_wait_for_selector(self.FORM, timeout=10000)

    def choose_option(self, option_locator: str):
        self.safe_click(option_locator)

