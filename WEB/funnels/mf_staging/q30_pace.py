from WEB.funnels.base_page import BasePage

class Q30_Pace(BasePage):
    CHOICES = {
        "as_fast_as_possible": 'label[for="choice-0"]',
        "slow_and_steady_wins_the_race": 'label[for="choice-1"]',
        "somewhere_between_the_two": 'label[for="choice-2"]',
    }

    def wait_for_page(self, timeout=10000):
        print("⏳ Жду страницу 'How fast would you prefer to lose weight?'...")
        self.page.wait_for_selector('form#survey-form', timeout=timeout)
        print("✅ Страница 'Pace' открыта")
        return self

    def select_option(self, value: str):
        key = value.lower().replace(" ", "_")
        selector = self.CHOICES.get(key)
        if selector:
            print(f"🔹 Выбираем вариант для вопроса 30: {value}")
            # Безопасный клик через label
            self.page.locator(selector).click()
            print(f"✅ Вариант '{value}' выбран")
        else:
            print(f"⚠️ Неизвестное значение для вопроса 30: {value}")
        return self

