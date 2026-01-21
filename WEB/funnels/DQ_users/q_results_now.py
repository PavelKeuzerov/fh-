from WEB.funnels.base_page import BasePage


class Q_ResultsNow(BasePage):
    URL_PART = "/checkout"

    FULL_NAME_INPUT = "input#fullName"
    EMAIL_INPUT = "input#email"
    PHONE_INPUT = "input#phone"

    SUBMIT_BUTTON = 'button[type="submit"]'

    def fill_user_info(self, full_name: str, email: str, phone: str | None = None):
        self.page.locator(self.FULL_NAME_INPUT).fill(full_name)
        self.page.locator(self.EMAIL_INPUT).fill(email)

        if phone:
            self.page.locator(self.PHONE_INPUT).fill(phone)

        return self

    def submit(self):
        self.page.locator(self.SUBMIT_BUTTON).click()
        self.page.wait_for_url("**/results/**", timeout=60000)
        return self
