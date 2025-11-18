from WEB.funnels.base_page import BasePage

class Q23_BloodPressure(BasePage):
    # Словарь с вариантами для удобного выбора
    OPTIONS = {
        "unsure": "label[for='choice-0']",
        "normal": "label[for='choice-1']",
        "elevated": "label[for='choice-2']",
        "high_stage_1": "label[for='choice-3']",
        "high_stage_2": "label[for='choice-4']",
    }

    def wait_for_page(self, timeout: int = 30000):
        self.page.wait_for_url("**/blood-pressure", timeout=timeout)
        self.page.wait_for_selector(self.OPTIONS["normal"], state="visible", timeout=timeout)
        return self

    def select_option(self, option: str):
        print(f"🔹 Заполняем вопрос 23 (Blood Pressure): {option}")
        selector = self.OPTIONS.get(option)
        if not selector:
            raise ValueError(f"Неизвестный вариант для Q23: {option}")
        self.safe_click(selector)
        return self  # для чейнинга


