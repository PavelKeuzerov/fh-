from WEB.funnels.base_page import BasePage

class Q29_MostExcited(BasePage):
    OPTIONS = {
        "lowest_price": "Lowest Price",
        "more_weight_loss": "More Weight Loss",
        "no_office_visit": "No Office Visit",
        "ai_nutritionist": "AI Nutritionist",
        "all_of_the_above": "All of the Above",
    }

    def wait_for_page(self, url_part: str = None, timeout: int = 30000):
        if url_part:
            self.page.wait_for_url(f"**/{url_part}", timeout=timeout)
        self.page.wait_for_selector("label", state="visible", timeout=timeout)
        return self

    def select_options(self, *options: str):
        for opt in options:
            self.page.locator(f'label:has-text("{self.OPTIONS[opt]}")').click()
        return self
