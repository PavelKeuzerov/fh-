from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage


class Q_EatingDisorders(BasePage):
    URL_PART = "/nutrition/eating-disorders"
    FORM = "form#survey-form"
    NONE = "none"
    ANOREXIA = "anorexia"
    BULIMIA = "bulimia"
    ARFID = "arfid"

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
