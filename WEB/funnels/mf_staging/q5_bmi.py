from WEB.funnels.base_page import BasePage


# class Q5_bmi(BasePage):
#     FEET_INPUT = "#feet"
#     INCHES_INPUT = "#inches"
#     WEIGHT_INPUT = "#weight"
#
#     def enter_bmi(self, feet="5", inches="5", weight="222"):
#
#         self.page.wait_for_selector(self.FEET_INPUT, state="visible", timeout=15000)
#         self.page.fill(self.FEET_INPUT, feet)
#
#         self.page.wait_for_selector(self.INCHES_INPUT, state="visible", timeout=15000)
#         self.page.fill(self.INCHES_INPUT, inches)
#
#         self.page.wait_for_selector(self.WEIGHT_INPUT, state="visible", timeout=15000)
#         self.page.fill(self.WEIGHT_INPUT, weight)

class Q5_bmi(BasePage):
    FEET_INPUT = "#feet"
    INCHES_INPUT = "#inches"
    WEIGHT_INPUT = "#weight"

    def _user_type_input(self, selector: str, value: str):
        locator = self.page.locator(selector)
        locator.wait_for(state="visible", timeout=15000)

        locator.evaluate("el => el.scrollIntoView({block: 'center'})")
        locator.focus()
        self.page.wait_for_timeout(50)

        locator.fill("")
        self.page.wait_for_timeout(50)

        for ch in value:
            locator.type(ch, delay=100)

        locator.dispatch_event("input")
        locator.dispatch_event("change")
        locator.evaluate("el => el.blur()")

        self.page.wait_for_function(
            """({ selector, value }) => document.querySelector(selector)?.value === value""",
            arg={"selector": selector, "value": value},
            timeout=15000
        )

    def enter_bmi(self, feet="5", inches="5", weight="222"):
        for selector, value in [
            (self.FEET_INPUT, feet),
            (self.INCHES_INPUT, inches),
            (self.WEIGHT_INPUT, weight),
        ]:
            self._user_type_input(selector, value)

        return self

