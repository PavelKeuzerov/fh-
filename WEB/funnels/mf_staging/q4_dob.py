from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q4_dob(BasePage):
    DOB_INPUT = "#dob"
    DOB_URL = "https://funnel-staging.fh.co/funnel/dob"

    def enter_dob(self, dob: str, timeout: int = 15000):
        self.page.wait_for_url(self.DOB_URL, timeout=timeout)

        dob_input = self.page.locator(self.DOB_INPUT)
        dob_input.wait_for(state="visible", timeout=timeout)

        dob_input.evaluate("el => el.scrollIntoView({ block: 'center' })")
        dob_input.focus()
        self.page.wait_for_timeout(50)

        dob_input.fill("")
        self.page.wait_for_timeout(50)

        for ch in dob:
            dob_input.type(ch, delay=100)

        dob_input.dispatch_event("input")
        dob_input.dispatch_event("change")
        dob_input.evaluate("el => el.blur()")

        self.page.wait_for_function(
            """({ value }) => document.querySelector('#dob')?.value === value""",
            arg={"value": dob},
            timeout=timeout
        )

        return self

