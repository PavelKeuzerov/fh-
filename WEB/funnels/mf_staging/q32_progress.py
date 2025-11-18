from WEB.funnels.base_page import BasePage

class Q32_Progress(BasePage):
    PROGRESS_BAR = 'div.bg-(--peach)'  # заполненный сегмент прогресс-бара
    PROGRESS_TEXT = 'div.flex.justify-between span.font-extrabold'  # текст процентов

    def wait_for_completion(self, timeout: int = 60000):
        """Ждем, пока прогресс достигнет 100%"""
        print("⏳ Жду завершения проверки квалификации...")
        self.page.wait_for_function(
            """(selector) => document.querySelector(selector)?.innerText.includes('100%')""",
            arg=self.PROGRESS_TEXT,
            timeout=timeout
        )
        print("✅ Проверка завершена, прогресс достиг 100%")
        return self

    def wait_for_next_page(self, url_part: str = "approval", timeout: int = 10000):
        """Ждем, пока перейдет на страницу approval"""
        self.page.wait_for_url(f"**/{url_part}**", timeout=timeout)
        print(f"✅ Перешли на страницу с частью URL: {url_part}")
        return self
