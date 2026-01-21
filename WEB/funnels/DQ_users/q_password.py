from playwright.async_api import expect

from WEB.funnels.base_page import BasePage


# class Q_Password(BasePage):
#
#     SUBMIT_BUTTON = "button[data-testid='FHButton']"
#     PASSWORD_INPUT = "input[type='password'][data-path='password']"
#
#     def enter_password_and_submit(self):
#         password_input = self.page.locator(self.PASSWORD_INPUT)
#         password_input.wait_for(state="visible", timeout=30000)
#
#         password = "111111"
#         password_input.fill("")
#         password_input.focus()
#
#         for ch in password:
#             password_input.type(ch, delay=50)
#
#         password_input.evaluate("el => el.blur()")
#
#         submit_button = self.page.locator(self.SUBMIT_BUTTON)
#         submit_button.wait_for(state="visible", timeout=30000)
#         submit_button.scroll_into_view_if_needed()
#         submit_button.click()

from playwright.sync_api import Page, expect


from playwright.sync_api import Page, expect



class Q_Password(BasePage):

    SUBMIT_BUTTON = "button[data-testid='FHButton']"
    PASSWORD_INPUT = "input[type='password'][data-path='password']"

    def wait_for_page(self):
        self.page.wait_for_url("**/account**", timeout=60000)
        return self

    def enter_password_and_submit(self):
        password_input = self.page.locator(self.PASSWORD_INPUT)
        password_input.wait_for(state="visible", timeout=30000)

        password = "111111"
        password_input.fill("")
        password_input.focus()

        for ch in password:
            password_input.type(ch, delay=50)

        password_input.evaluate("el => el.blur()")
        self.page.wait_for_timeout(5000)
        submit_button = self.page.locator(self.SUBMIT_BUTTON)
        submit_button.wait_for(state="visible", timeout=30000)
        submit_button.click(force=True)
        self.page.wait_for_timeout(5000)
        return self



