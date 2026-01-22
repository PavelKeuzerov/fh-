from WEB.funnels.base_page import BasePage

class Q5_bmi(BasePage):
    FEET_INPUT = "#feet"
    INCHES_INPUT = "#inches"
    WEIGHT_INPUT = "#weight"

    def _user_type_input(self, selector: str, value: str):
        locator = self.page.locator(selector)
        locator.wait_for(state="visible", timeout=20000)

        locator.evaluate("el => el.scrollIntoView({block: 'center'})")
        locator.focus()

        self.page.wait_for_timeout(250)

        locator.fill("")
        self.page.wait_for_timeout(250)

        for ch in value:
            locator.type(ch, delay=120)

        locator.dispatch_event("input")
        locator.dispatch_event("change")
        locator.evaluate("el => el.blur()")

        self.page.wait_for_function(
            """({ selector, value }) => document.querySelector(selector)?.value === value""",
            arg={"selector": selector, "value": value},
            timeout=20000
        )

    def enter_bmi(self, feet="5", inches="5", weight="222"):
        # пауза на загрузку страницы
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(500)

        for selector, value in [
            (self.FEET_INPUT, feet),
            (self.INCHES_INPUT, inches),
            (self.WEIGHT_INPUT, weight),
        ]:
            self._user_type_input(selector, value)

            # пауза между полями
            self.page.wait_for_timeout(300)

        return self


