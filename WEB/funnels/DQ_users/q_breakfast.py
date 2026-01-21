from WEB.funnels.base_page import BasePage
from playwright.sync_api import Page


class Q_Breakfast(BasePage):

    CHECKBOX_OATMEAL = "input#oatmeal"
    CHECKBOX_SMOOTHIES = "input#smoothies"
    CHECKBOX_TOAST = "input#toast"
    CHECKBOX_EGG = "input#egg"
    CHECKBOX_SANDWICHES_WRAPS = "input#sandwiches-wraps"
    CHECKBOX_PANCAKE_WAFFLE_TOAST = "input#pancake-waffle-toast"
    CHECKBOX_ALL = "input#all"

    def __init__(self, page: Page):
        super().__init__(page)

    def choose_checkbox(self, label_text: str):
        label_locator = f'label:has-text("{label_text}")'
        checkbox_locator = f'{label_locator} input[type="checkbox"]'

        self.safe_wait_for_selector(label_locator)
        self.page.locator(label_locator).click()
        if not self.page.locator(checkbox_locator).is_checked():
            self.page.locator(label_locator).click()



