from WEB.funnels.base_page import BasePage

class LandingPage(BasePage):
    URL_OL_SMD = "https://landing-staging.fh.co/?affid=enableOpenLoopFHPlusMigration"
    URL_OL_BRAND = "https://landing-staging.fh.co/medication-tirzepatide-discount-01/"
    SEE_IF_YOU_QUALIFY_SELECTOR = 'a.btn:has-text("See if you qualify")'

    URL_MAP = {
        "ol_smd": URL_OL_SMD,
        "ol_brand": URL_OL_BRAND
    }

    def open_and_go_to_funnel(self, url_key: str):
        url = self.URL_MAP[url_key]

        self.page.goto(url)

        button = self.page.locator(self.SEE_IF_YOU_QUALIFY_SELECTOR).first
        button.evaluate("el => el.click()")

        return self


