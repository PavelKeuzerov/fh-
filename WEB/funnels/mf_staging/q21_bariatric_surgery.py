from WEB.funnels.base_page import BasePage

class Q21_BariatricSurgery(BasePage):
    CHOICE_NOT_AT_ALL = 'label[for="choice-0"]'

    def wait_for_url_part(self, part: str, timeout: int = 10000):
        self.page.wait_for_url(f"**/{part}", timeout=timeout)
        return self

    def select_surgery(self, value: str):
        print("🔹 Заполняем вопрос 21 (Bariatric Surgery)...")
        if value == "not_at_all":
            self.safe_click(self.CHOICE_NOT_AT_ALL)
        else:
            print(f"⚠️ Неизвестное значение: {value}")

