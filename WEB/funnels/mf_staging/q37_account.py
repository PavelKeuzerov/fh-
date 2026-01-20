from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q37_Account(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    def enter_password_and_submit(self):
        password_input = self.page.locator("input[type='password'][data-path='password']")
        password_input.wait_for(state="visible", timeout=30000)

        password = "StagingQA!2026"
        password_input.fill("")
        password_input.focus()

        for ch in password:
            password_input.type(ch, delay=50)

        self.page.wait_for_timeout(50)
        password_input.evaluate("el => el.blur()")
        self.page.wait_for_timeout(200)

        submit_selector = "button[data-testid='FHButton']"
        submit_button = self.page.locator(submit_selector)
        submit_button.wait_for(state="visible", timeout=30000)
        submit_button.scroll_into_view_if_needed()

        try:
            with self.page.expect_navigation(timeout=45000):
                submit_button.click()
        except Exception as e:
            raise RuntimeError(f"Не удалось отправить форму аккаунта: {e}")

        return self





