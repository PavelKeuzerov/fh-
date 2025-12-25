from WEB.funnels.base_page import BasePage

class Q30_Pace(BasePage):
    CHOICES = {
        "as_fast_as_possible": 'label[for="choice-0"]',
        "slow_and_steady_wins_the_race": 'label[for="choice-1"]',
        "somewhere_between_the_two": 'label[for="choice-2"]',
    }

    def wait_for_page(self, timeout=10000):
        self.page.wait_for_selector('form#survey-form', timeout=timeout)
        return self

    def select_option(self, value: str):
        key = value.lower().replace(" ", "_")
        selector = self.CHOICES.get(key)
        self.page.locator(selector).click()

