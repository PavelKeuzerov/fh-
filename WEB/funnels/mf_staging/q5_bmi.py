from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage
from WEB.funnels.locators import Common

class Q5_bmi(BasePage):

    FEET_INPUT = '#feet'
    INCHES_INPUT = '#inches'
    WEIGHT_INPUT = '#weight'

    def __init__(self, page: Page):
        super().__init__(page)

    def enter_bmi(self, feet: str = "5", inches: str = "5", weight: str = "222"):
        # Ждём появления всех полей
        self.safe_wait_for_selector(self.FEET_INPUT)
        self.safe_wait_for_selector(self.INCHES_INPUT)
        self.safe_wait_for_selector(self.WEIGHT_INPUT)

        # Вводим значения
        self.page.fill(self.FEET_INPUT, feet)
        self.page.fill(self.INCHES_INPUT, inches)
        self.page.fill(self.WEIGHT_INPUT, weight)

        # Генерируем события input/change для активации кнопки Next
        for selector in [self.FEET_INPUT, self.INCHES_INPUT, self.WEIGHT_INPUT]:
            self.page.eval_on_selector(selector, "el => el.dispatchEvent(new Event('input'))")
            self.page.eval_on_selector(selector, "el => el.dispatchEvent(new Event('change'))")

        print(f"✅ Введены значения BMI: {feet} ft, {inches} in, {weight} lbs")