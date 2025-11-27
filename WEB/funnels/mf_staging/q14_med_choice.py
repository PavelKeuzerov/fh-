from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q14_med_choice(BasePage):

    WEGO_PEN = "choice-4"
    ZEPB_VIAL = "choice-5"
    OZEM_INJ = "choice-6"
    GLP1_INJECTION = "choice-1"
    GLP1_GIP_PILL = "choice-2"
    GLP1_PILL = "choice-3"
    NOT_SURE = "choice-0"

    def __init__(self, page: Page):
        super().__init__(page)

    # def select_medication(self, choice_id: str):
    #     selector = f'label[for="{choice_id}"]'
    #     self.safe_wait_for_selector(selector)
    #     self.page.locator(selector).click(force=True)
    #     print(f"✅ Выбран вариант: {choice_id}")

    def select_medication(self, choice_id: str):
        selector = f'label[for="{choice_id}"]'

        fallback = f'label:has(input[id="{choice_id}"])'

        locator = self.page.locator(selector)
        if locator.count() == 0:
            locator = self.page.locator(fallback)

        print(f"Используемый селектор ({choice_id}): {locator}")

        locator.wait_for(state="visible", timeout=15000)

        for attempt in range(5):
            try:
                print(f"Попытка клика #{attempt + 1}")

                locator.scroll_into_view_if_needed()

                self.page.wait_for_timeout(150)

                locator.click(force=True)

                input_locator = self.page.locator(f'input[id="{choice_id}"]')
                if input_locator.is_checked():
                    print(f"🎉 Успешно выбрано: {choice_id}")
                    return

            except Exception as e:
                print(f"⚠️ Ошибка клика: {e}")

            self.page.wait_for_timeout(200)

        raise Exception(f"❌ Не удалось выбрать вариант {choice_id} после 5 попыток!")




