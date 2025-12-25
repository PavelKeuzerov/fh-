from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q19_MentalWellBeing(BasePage):

    NOT_AT_ALL = "frequency_not_at_all"
    SEVERAL_DAYS = "frequency_several_days"
    MORE_THAN_HALF = "frequency_more_than_half"
    NEARLY_EVERYDAY = "frequency_nearly_everyday"

    def __init__(self, page: Page):
        super().__init__(page)

    # def select_one_frequency(self, value: str):
    #     selector = f'label:has(input[value="{value}"])'
    #     self.safe_wait_for_selector(selector, timeout=20000)
    #     label = self.page.locator(selector)
    #     label.scroll_into_view_if_needed()
    #
    #     try:
    #         label.click()
    #         print(f"✅ Клик по {value} через label.click()")
    #     except Exception as e:
    #         print(f"⚠️ label.click() не сработал: {e}")
    #         self.page.evaluate(
    #             """(sel) => {
    #                 const el = document.querySelector(sel);
    #                 if (el) el.click();
    #             }""",
    #             selector,
    #         )
    #         print(f"✅ JS click выполнен по {selector}")
    #
    #     checked = self.page.locator(f'input[value="{value}"]').is_checked()
    #     if checked:
    #         print(f"✅ Подтверждено: {value} выбран")
    #     else:
    #         raise AssertionError(f"❌ После клика {value} не выбран")

    def select_one_frequency(self, value: str):
        selector = f'label:has(input[value="{value}"])'
        self.safe_wait_for_selector(selector, timeout=20000)
        label = self.page.locator(selector)
        label.scroll_into_view_if_needed()
        label.click()


