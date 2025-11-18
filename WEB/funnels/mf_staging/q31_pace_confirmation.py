from WEB.funnels.base_page import BasePage

class Q31_PaceConfirmation(BasePage):
    CHOICES = {
        "yes_amazing": 'label[for="choice-0"]',
        "no_faster": 'label[for="choice-1"]',
        "too_fast": 'label[for="choice-2"]',
    }

    def wait_for_page(self, url_part: str = "pace-confirmation", timeout: int = 10000):
        print(f"⏳ Жду страницу Pace Confirmation ({url_part})...")
        self.page.wait_for_url(f"**/{url_part}", timeout=timeout)
        self.page.wait_for_selector('form#survey-form', state="visible", timeout=timeout)
        print("✅ Страница Pace Confirmation открыта")
        return self

    def select_option(self, option: str):
        key = option.lower().replace(" ", "_")
        selector = self.CHOICES.get(key)
        if selector:
            print(f"🔹 Выбираем вариант Pace Confirmation: {option}")
            self.safe_click(selector)  # безопасный клик через label
        else:
            print(f"⚠️ Неизвестный вариант для Pace Confirmation: {option}")
        return self