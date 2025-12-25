from WEB.funnels.base_page import BasePage

class Q28_HearAboutUs(BasePage):
    OPTIONS = {
        "doctor": "Doctor",
        "friend": "Friend",
        "social_media": "Social Media",
    }

    def wait_for_page(self, url_part: str = None, timeout: int = 30000):
        if url_part:
            self.page.wait_for_url(f"**/{url_part}", timeout=timeout)
        self.page.wait_for_selector("label", state="visible", timeout=timeout)
        return self

    def select_option(self, option: str):
        self.page.locator(f'label:has-text("{self.OPTIONS[option]}")').click()
        return self

