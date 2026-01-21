from WEB.funnels.base_page import BasePage

class Q_ApplyDiscount(BasePage):
    APPLY_DISCOUNT_BUTTON = 'button[data-testid="FHButton"]:has-text("Apply Discount")'

    def apply_discount(self, timeout: int = 30000):
        button = self.page.locator(self.APPLY_DISCOUNT_BUTTON)
        button.wait_for(state="visible", timeout=timeout)
        button.wait_for(state="attached", timeout=timeout)
        button.scroll_into_view_if_needed()
        button.click()

        return self
