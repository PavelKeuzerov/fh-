from WEB.funnels.base_page import BasePage

class Q20_Depression(BasePage):
    CHOICE_NOT_AT_ALL = 'label[for="choice-0"]'

    def wait_for_url_part(self, part: str, timeout: int = 10000):
        self.page.wait_for_url(f"**/{part}", timeout=timeout)
        return self

    def select_frequency(self, value: str):
        self.safe_click(self.CHOICE_NOT_AT_ALL)
        return self
