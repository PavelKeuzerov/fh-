from WEB.funnels.base_page import BasePage

class Q24_HeartRate(BasePage):
    OPTIONS = {
        "dont_know": 'label[for="choice-0"]',
        "less_60": 'label[for="choice-1"]',
        "normal_60_100": 'label[for="choice-2"]',
        "over_100": 'label[for="choice-3"]',
        "over_110": 'label[for="choice-4"]',
    }

    def wait_for_page(self, timeout: int = 30000):
        self.page.wait_for_url("**/heart-rate", timeout=timeout)
        self.page.wait_for_selector(self.OPTIONS["normal_60_100"], state="visible", timeout=timeout)
        return self

    def select_option(self, option: str):
        print(f"🔹 Заполняем вопрос 24 (Heart Rate), выбираем: {option}")
        selector = self.OPTIONS.get(option)
        if selector:
            self.safe_click(selector)
        else:
            print(f"⚠️ Неизвестный вариант: {option}")
        return self  # для чейнинга
