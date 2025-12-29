from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q39_ResultsMedChoiceTirzOL(BasePage):
    TIRZEPATIDE = "Tirzepatide"
    SEMAGLUTIDE = "Semaglutide"

    def __init__(self, page: Page):
        super().__init__(page)
        self.selected_med = None

    def select_medication(self, med_name: str):
        selector = f'.mantine-Card-root:has-text("{med_name}")'
        self.safe_wait_for_selector(selector, timeout=15000)
        self.page.locator(selector).first.click(force=True)
        self.selected_med = med_name
        return self

    def click_next(self, timeout: int = 15000):
        next_btn = self.page.locator(
            'button[data-testid="FHButton"]:has-text("Next")'
        )
        next_btn.wait_for(state="visible", timeout=timeout)
        next_btn.scroll_into_view_if_needed()
        next_btn.click(force=True)

        # ✅ SPA-safe ожидание
        next_btn.wait_for(state="detached", timeout=timeout)
        return self




