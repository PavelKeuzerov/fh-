from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q5_bmi(BasePage):
    FEET_INPUT = "#feet"
    INCHES_INPUT = "#inches"
    WEIGHT_INPUT = "#weight"

    # def enter_bmi(self, feet="5", inches="5", weight="222"):
    #
    #     print(f"⏳ Жду элемент: {self.FEET_INPUT}")
    #     self.page.wait_for_selector(self.FEET_INPUT, state="visible", timeout=15000)
    #     print(f"✅ Найден: {self.FEET_INPUT}")
    #     self.page.fill(self.FEET_INPUT, feet)
    #
    #     print(f"⏳ Жду элемент: {self.INCHES_INPUT}")
    #     self.page.wait_for_selector(self.INCHES_INPUT, state="visible", timeout=15000)
    #     print(f"✅ Найден: {self.INCHES_INPUT}")
    #     self.page.fill(self.INCHES_INPUT, inches)
    #
    #     print(f"⏳ Жду элемент: {self.WEIGHT_INPUT}")
    #     self.page.wait_for_selector(self.WEIGHT_INPUT, state="visible", timeout=15000)
    #     print(f"✅ Найден: {self.WEIGHT_INPUT}")
    #     self.page.fill(self.WEIGHT_INPUT, weight)
    #
    #     print(f"✅ Введены значения BMI: {feet} ft, {inches} in, {weight} lbs")

    def enter_bmi(self, feet="5", inches="5", weight="222"):
        for selector, value in [(self.FEET_INPUT, feet),
                                (self.INCHES_INPUT, inches),
                                (self.WEIGHT_INPUT, weight)]:
            locator = self.page.locator(selector)
            locator.wait_for(state="visible", timeout=15000)
            locator.fill(value)
            locator.dispatch_event("input")
            locator.dispatch_event("change")

            self.page.wait_for_function(
                f'document.querySelector("{selector}").value === "{value}"',
                timeout=5000
            )

