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

    def safe_wait_for_selector(self, selector: str, timeout: int = 10000):
        try:
            self.page.wait_for_selector(selector, timeout=timeout)
        except Exception as e:
            raise AssertionError(
            )

    def click_next(self, timeout=15000):
        next_btn = self.page.locator(
            'button[data-testid="FHButton"]:has-text("Next")'
        )
        next_btn.wait_for(state="visible", timeout=timeout)
        next_btn.scroll_into_view_if_needed()
        next_btn.click(force=True)

        next_btn.wait_for(state="detached", timeout=timeout)

    def safe_click(self, selector: str):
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
                    return
            except Exception:
                pass
            time.sleep(0.2)
        raise TimeoutError(f"Не удалось выбрать вариант {selector} за {timeout}s")

    def wait_for_url_part(self, part: str, timeout: int = 10000):
            self.page.wait_for_url(f"**/{part}", timeout=timeout)

    def optional_click(self, selector: str, timeout: int = 5000) -> bool:
        el = self.page.locator(selector).first
        try:
            el.wait_for(state="visible", timeout=timeout)
            el.scroll_into_view_if_needed()
            el.click()
            return True
        except:
            return False


