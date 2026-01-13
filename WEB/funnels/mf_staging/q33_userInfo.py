import time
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

        # digits = ''.join(filter(str.isdigit, phone))
        digits = ''.join([ch for ch in phone if ch.isdigit()])
        if digits.startswith("1"):
            digits = digits[1:]

        phone_input = self.page.locator(self.PHONE_INPUT)
        phone_input.wait_for(state="visible", timeout=10000)
        phone_input.click()

        for digit in digits:
            phone_input.press(digit)
            self.page.wait_for_timeout(100)
        #
        # # Скриншот после ввода
        # screenshot_path = f"screenshots/phone_input_{int(time.time())}.png"
        # self.page.screenshot(path=screenshot_path)
        # print(f"📸 Скриншот телефона сохранён: {screenshot_path}")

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


