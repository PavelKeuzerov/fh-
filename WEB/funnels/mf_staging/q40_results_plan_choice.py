# from playwright.sync_api import Page
# from WEB.funnels.base_page import BasePage
#
# class Q40_ResultsPlanChoice(BasePage):
#
#     PLAN_12_MONTH = "12 month plan"
#     PLAN_6_MONTH = "6 month plan"
#     PLAN_12_WEEK = "12 week plan"
#     PLAN_4_WEEK = "4 week plan"
#     PLAN_3_MONTH = "3 Month Program"
#     PLAN_MONTHLY = "Monthly"
#
#     def __init__(self, page: Page):
#         super().__init__(page)
#
#     def select_plan(self, plan_name: str):
#         selector = f'.mantine-RadioCard-card:has-text("{plan_name}")'
#         self.safe_wait_for_selector(selector, timeout=10000)
#         card = self.page.locator(selector)
#         card.click(force=True)
#         print(f"✅ Выбран план: {plan_name}")
#         return self
#
#     def continue_to_checkout(self):
#         button_selector = 'button[data-testid="FHButton"]'
#         self.safe_wait_for_selector(button_selector)
#         self.page.locator(button_selector).click(force=True)
#         print("➡️ Нажата кнопка Continue to Checkout")


from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q40_ResultsPlanChoice(BasePage):

    PLAN_12_MONTH = "12 month plan"
    PLAN_6_MONTH = "6 month plan"
    PLAN_12_WEEK = "12 week plan"
    PLAN_4_WEEK = "4 week plan"
    PLAN_3_MONTH = "3 Month Program"
    PLAN_MONTHLY = "Monthly"

    def __init__(self, page: Page):
        super().__init__(page)

    def select_plan(self, plan_name: str):
        # Находим карточку плана по тексту
        selector = f'.mantine-RadioCard-card:has-text("{plan_name}")'
        self.safe_wait_for_selector(selector, timeout=10000)
        card = self.page.locator(selector)
        card.scroll_into_view_if_needed()
        card.click(force=True)
        print(f"✅ Выбран план: {plan_name}")
        return self

    def continue_to_checkout(self):
        # Находим конкретную кнопку по тексту "Continue to Checkout"
        button_selector = 'button[data-testid="FHButton"]:has-text("Continue to Checkout")'
        self.safe_wait_for_selector(button_selector, timeout=10000)
        button = self.page.locator(button_selector)
        button.scroll_into_view_if_needed()
        button.click(force=True)
        print("➡️ Нажата кнопка Continue to Checkout")
        return self

