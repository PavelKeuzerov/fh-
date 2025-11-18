from WEB.funnels.base_page import BasePage

class Q27_MedicationAllergies(BasePage):
    OPTIONS = {
        "no": "No",
        "yes": "Yes",
    }

    def wait_for_page(self, url_part: str = None, timeout: int = 30000):
        """Ждем загрузки страницы и видимости опций"""
        if url_part:
            print(f"⏳ Жду страницу Medication Allergies с частью URL {url_part}...")
            self.page.wait_for_url(f"**/{url_part}", timeout=timeout)
            print(f"✅ Страница Medication Allergies открыта")
        self.page.wait_for_selector("label", state="visible", timeout=timeout)
        return self

    def select_option(self, option: str):
        """Выбираем вариант по тексту внутри label"""
        print(f"🔹 Выбираем вариант '{option}'")
        self.page.locator(f'label:has-text("{self.OPTIONS[option]}")').click()
        print(f"✅ Вариант '{option}' выбран")
        return self
