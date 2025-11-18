from WEB.funnels.base_page import BasePage

class InterstitialReasonsPage(BasePage):
    def wait_for_url_part(self, part: str, timeout: int = 10000):
        print(f"⏳ Жду переход на страницу с частью URL: {part}")
        self.page.wait_for_url(f"**/{part}", timeout=timeout)
        print(f"✅ Перешли на страницу с частью URL: {part}")
        return self  # <- ОБЯЗАТЕЛЬНО

