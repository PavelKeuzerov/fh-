from playwright.sync_api import Page


class Q16_type2_diabetes:
    NO = "choice-0"
    YES = "choice-1"

    def __init__(self, page: Page):
        self.page = page

    def select_option(self, option: str):
        """Выбирает вариант ответа (Yes / No) через label"""
        label = self.page.locator(f'label[for="{option}"]')
        label.wait_for(state="visible", timeout=5000)

        # Клик по label
        label.click()

        # Проверяем, что элемент реально выбран
        assert label.get_attribute("aria-checked") == "true", f"{option} не выбран"

        value_text = "Yes" if option == self.YES else "No"
        print(f"✅ Выбран ответ: {value_text}")