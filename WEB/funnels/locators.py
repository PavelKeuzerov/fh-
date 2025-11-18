
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError

class Common:
    NEXT_BTN = '[data-action-main-button="true"], button[data-test="submit"]'

    @classmethod
    def click_next(cls, page: Page, timeout: int = 3000):
        next_btn = page.locator(cls.NEXT_BTN)

        try:
            # Ждём видимость кнопки
            next_btn.wait_for(state="visible", timeout=timeout)
            next_btn.scroll_into_view_if_needed()

            # Проверяем, что кнопка не disabled
            is_disabled = page.evaluate(
                'el => el.disabled', next_btn.element_handle()
            )
            if is_disabled:
                raise AssertionError("Кнопка Next есть, но disabled")

            href = next_btn.get_attribute("href")

            try:
                next_btn.click()
                print(f"➡️ Кнопка Next нажата (href={href})")
            except Exception:
                print("⚠️ Пробуем клик через JS")
                page.evaluate(
                    'document.querySelector("[data-action-main-button=\'true\'], button[data-test=\'submit\']").click()'
                )

            # Ждём завершения перехода / анимации
            page.wait_for_timeout(1000)
            page.wait_for_load_state("networkidle", timeout=3000)

        except PlaywrightTimeoutError as e:
            # Убираем скриншоты и HTML
            raise AssertionError(f"❌ Кнопка Next не появилась за {timeout}ms: {e}")
