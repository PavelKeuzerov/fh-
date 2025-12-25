from WEB.funnels.base_page import BasePage

class Q27_MedicationAllergies(BasePage):
    OPTIONS = {
        "no": "No",
        "yes": "Yes",
    }

    def wait_for_page(self, url_part: str = None, timeout: int = 30000):
        if url_part:
            self.page.wait_for_url(f"**/{url_part}", timeout=timeout)
        self.page.wait_for_selector("label", state="visible", timeout=timeout)
        return self

    def select_option(self, option: str):
        self.page.locator(f'label:has-text("{self.OPTIONS[option]}")').click()
        return self
