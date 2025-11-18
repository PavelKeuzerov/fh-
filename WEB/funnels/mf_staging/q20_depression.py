from WEB.funnels.base_page import BasePage

class Q20_Depression(BasePage):
    CHOICE_NOT_AT_ALL = 'label[for="choice-0"]'

    def wait_for_url_part(self, part: str, timeout: int = 10000):
        print(f"⏳ Жду переход на страницу с частью URL: {part}")
        self.page.wait_for_url(f"**/{part}", timeout=timeout)
        print(f"✅ Перешли на страницу с частью URL: {part}")
        return self  # ✅ обязательно для чейнинга

    def select_frequency(self, value: str):
        print("🔹 Заполняем вопрос 20 (Depression)...")
        if value == "not_at_all":
            self.safe_click(self.CHOICE_NOT_AT_ALL)
        else:
            print(f"⚠️ Неизвестное значение: {value}")
        return self  # ✅ обязательно для чейнинга
