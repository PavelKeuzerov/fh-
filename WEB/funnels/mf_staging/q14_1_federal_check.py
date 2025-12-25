from WEB.funnels.base_page import BasePage

class Q14_1_federal_check(BasePage):

    NO = "choice-0"
    YES = "choice-1"
    FEDERAL_CHECK_URL = "https://funnel-staging.fh.co/funnel/federal-assistance-check"

    def select_option_no(self, timeout: int = 10000):
        self.page.wait_for_url(self.FEDERAL_CHECK_URL, timeout=timeout)
        label = self.page.locator(f'label[for="{self.NO}"]')
        label.wait_for(state="visible", timeout=5000)
        label.click()


