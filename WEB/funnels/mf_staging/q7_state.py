from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q7_state(BasePage):
    STATE_SELECT = "#state"

    def __init__(self, page: Page):
        super().__init__(page)

    def choose_state(self, state_value: str = "CA"):
        """
        Выбирает штат по его value (например, 'CA' для California)
        """
        self.safe_wait_for_selector(self.STATE_SELECT)
        select_elem = self.page.locator(self.STATE_SELECT)
        select_elem.select_option(state_value)
        print(f"✅ Выбран штат: {state_value}")