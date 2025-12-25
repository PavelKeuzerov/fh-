from WEB.funnels.base_page import BasePage

class Q25_Men2(BasePage):
    OPTIONS = {
        "no": 'input#no',
        "yes": 'input#yes',
    }

    def wait_for_page(self, url_part: str = None, timeout: int = 30000):
        if url_part:
            self.page.wait_for_url(f"**/{url_part}", timeout=timeout)
        return self

    def select_option(self, option: str):
        self.page.locator(f'label:has-text("{option.capitalize()}")').click()
        return self

