from WEB.funnels.base_page import BasePage

class Q25_Men2(BasePage):
    OPTIONS = {
        "no": 'input#no',
        "yes": 'input#yes',
    }

    def wait_for_page(self, url_part: str = None, timeout: int = 30000):
        """Ждём страницу и логируем"""
        print(f"⏳ Жду страницу Men2{' с частью URL ' + url_part if url_part else ''}...")
        if url_part:
            self.page.wait_for_url(f"**/{url_part}", timeout=timeout)
        print("✅ Страница Men2 открыта")
        return self

    def select_option(self, option: str):
        """Выбираем вариант через клик по тексту внутри label"""
        print(f"🔹 Ищем и кликаем вариант '{option}'")
        self.page.locator(f'label:has-text("{option.capitalize()}")').click()
        print(f"✅ Вариант '{option}' выбран")
        return self

