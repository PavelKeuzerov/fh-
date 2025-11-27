from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q39_ResultsMedChoice(BasePage):
    """Вопрос: выбор медикамента на странице результатов"""

    # Варианты (названия для удобства)
    TIRZEPATIDE = "Tirzepatide"
    SEMAGLUTIDE = "Semaglutide"

    def __init__(self, page: Page):
        super().__init__(page)

    def select_medication(self, med_name: str):
        selector = f'.mantine-Card-root:has-text("{med_name}")'
        self.safe_wait_for_selector(selector, timeout=10000)
        card = self.page.locator(selector)
        card.click(force=True)
        print(f"✅ Выбран препарат: {med_name}")
        return self

    def click_next(self, timeout: int = 10000):
        next_btn_selector = 'button[data-testid="FHButton"]:has-text("Next")'
        next_btn = self.page.locator(next_btn_selector)
        next_btn.wait_for(state="visible", timeout=timeout)
        next_btn.scroll_into_view_if_needed()

        next_btn.click(force=True)
        print("➡️ Кнопка Next нажата")

        self.page.wait_for_timeout(1000)
        self.page.wait_for_load_state("networkidle", timeout=timeout)

