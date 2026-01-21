from playwright.async_api import Page

from WEB.funnels.base_page import BasePage

class Q_Lunch(BasePage):
    URL_PART = "/nutrition/lunch"
    FORM = "form#survey-form"

    LUNCH_SANDWICHES_WRAPS = "sandwiches-wraps"
    LUNCH_SALADS_BOWLS = "salads-bowls"
    LUNCH_SOUPS = "soups"
    LUNCH_MEAL_PREP = "meal-prep-friendly-meals"
    LUNCH_SHEET_PAN = "sheet-pan-meals"
    LUNCH_ANY = "any"

    def __init__(self, page: Page):
        super().__init__(page)

    def choose_checkbox(self, value: str):
        label_locator = f'label[for="{value}"]'
        checkbox_locator = f'input#{value}'

        self.safe_wait_for_selector(label_locator)

        self.page.locator(label_locator).click()

        if not self.page.locator(checkbox_locator).is_checked():
            self.page.locator(label_locator).click()

        return self
