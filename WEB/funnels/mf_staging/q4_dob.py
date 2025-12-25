from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q4_dob(BasePage):
    DOB_INPUT = "#dob"
    DOB_URL = "https://funnel-staging.fh.co/funnel/dob"

    def __init__(self, page: Page):
        super().__init__(page)

    def enter_dob(self, date_value: str = "11-11-1987", timeout: int = 10000):
        self.page.wait_for_url(self.DOB_URL, timeout=timeout)

        self.safe_wait_for_selector(self.DOB_INPUT, timeout=timeout)

        self.page.eval_on_selector(
            self.DOB_INPUT,
            f"""el => {{
                el.value = '{date_value}';
                el.dispatchEvent(new Event('input', {{ bubbles: true }}));
                el.dispatchEvent(new Event('change', {{ bubbles: true }}));
                el.dispatchEvent(new Event('blur', {{ bubbles: true }}));
            }}"""
        )
        self.page.wait_for_timeout(300)