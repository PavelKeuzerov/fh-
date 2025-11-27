import time
from playwright.sync_api import Page, TimeoutError
from playwright.async_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def dismiss_alert_if_present(self):
        def on_dialog(dialog):
            dialog.dismiss()
        self.page.once("dialog", on_dialog)
        self.page.wait_for_timeout(1000)

    def safe_wait_for_selector(self, selector: str, timeout: int = 5000):
        print(f"⏳ Жду элемент: {selector}")
        try:
            self.page.wait_for_selector(selector, timeout=timeout)
            print(f"✅ Найден: {selector}")
        except Exception as e:
            self.page.screenshot(path="error_waiting_for_selector.png", full_page=True)
            html = self.page.content()
            with open("error_page.html", "w") as f:
                f.write(html)
            raise AssertionError(f"❌ Элемент не найден по селектору '{selector}' за {timeout} мс: {e}")

    def safe_click(self, selector: str):
        """Безопасный клик с ожиданием видимости."""
        try:
            self.page.wait_for_selector(selector, state="visible", timeout=2000)
            self.page.click(selector)
        except Exception as e:
            print(f"⚠️ Не удалось кликнуть по {selector}: {e}")

    def wait_content_ready(self, selector="h3", timeout=10000):
        self.page.wait_for_selector(selector, timeout=timeout)

    def select_option_safe(self, selector: str, timeout: int = 10):
        end_time = time.time() + timeout
        locator = self.page.locator(selector)
        while time.time() < end_time:
            try:
                locator.scroll_into_view_if_needed()
                locator.click(force=True)
                is_checked = self.page.evaluate(
                    f'document.querySelector("{selector} input, {selector}").checked'
                )
                if is_checked:
                    print(f"✅ Выбран вариант: {selector}")
                    return
            except Exception:
                pass
            time.sleep(0.2)
        raise TimeoutError(f"Не удалось выбрать вариант {selector} за {timeout}s")

    def wait_for_url_part(self, part: str, timeout: int = 10000):
        """Ожидание, пока URL содержит нужную часть."""
        try:
            self.page.wait_for_url(f"**/{part}", timeout=timeout)
            print(f"✅ Перешли на страницу {part}")
        except Exception as e:
            print(f"❌ Ошибка при ожидании URL {part}: {e}")
