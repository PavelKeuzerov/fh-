from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q9_needles(BasePage):
    EXTREMELY_COMFORTABLE = "extremely_comfortable"
    SOMEWHAT_COMFORTABLE = "somewhat_comfortable"
    A_LITTLE_UNCOMFORTABLE = "a_little_uncomfortable"
    NOT_COMFORTABLE = "not_comfortable"

    def __init__(self, page: Page):
        super().__init__(page)

    def select_comfort_level(self, value: str):
        radio_label = self.page.locator(f'label:has(input[value="{value}"])')
        self.safe_wait_for_selector(f'label:has(input[value="{value}"])')
        radio_label.click()
        print(f"✅ Выбран уровень комфорта с иглой: {value}")
