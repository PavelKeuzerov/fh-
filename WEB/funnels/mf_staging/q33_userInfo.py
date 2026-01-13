from WEB.funnels.base_page import BasePage

class Q33_UserInfo(BasePage):
    FULL_NAME_INPUT = 'input[placeholder="First Last"]'
    EMAIL_INPUT = 'input[placeholder="Your Email"]'
    PHONE_INPUT = 'input[placeholder="+1 (201) 555-0123"]'
    SUBMIT_BUTTON = 'button:has-text("View results")'

    def wait_for_page(self, url_part: str = "approval", timeout: int = 30000):
        self.page.wait_for_url(f"**/{url_part}**", timeout=timeout)
        self.page.wait_for_selector(self.FULL_NAME_INPUT, state="visible", timeout=timeout)
        return self

    def fill_user_info(self, full_name: str, email: str, phone: str):

        self.page.locator(self.FULL_NAME_INPUT).fill(full_name)
        self.page.locator(self.EMAIL_INPUT).fill(email)

        phone_input = self.page.locator(self.PHONE_INPUT)
        phone_input.click()
        phone_input.evaluate("el => el.value = ''")
        for char in phone:
            phone_input.press(char)
            self.page.wait_for_timeout(50)

        return self

    def submit(self):
        self.page.evaluate("""
            () => {
                const form = document.querySelector('form');
                if (form) form.requestSubmit();
            }
        """)
        self.page.wait_for_url("**/results/**", timeout=60000)
        return self

    def wait_for_results_page(self, timeout=60000):
        self.page.wait_for_url("**/results/**", timeout=timeout)
        return self




