from WEB.funnels.base_page import BasePage

class LandingPage(BasePage):
    URL = "https://landing-staging.fh.co/?affid=enableOpenLoopFHPlusMigration"
    SEE_IF_YOU_QUALIFY_SELECTOR = 'a.btn:has-text("See if you qualify")'

    def open_and_go_to_funnel(self):

        self.page.goto(self.URL)
        print(f"🌐 Открыт лендинг: {self.URL}")

        button = self.page.locator(self.SEE_IF_YOU_QUALIFY_SELECTOR).first
        button.evaluate("el => el.click()")
        print("➡️ JS-клик по кнопке 'See if you qualify'")

        return self

