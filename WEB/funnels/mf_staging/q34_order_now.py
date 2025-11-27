from playwright.async_api import Page
from playwright.sync_api import expect
from WEB.funnels.base_page import BasePage

class Q34_OrderNow(BasePage):
    # BUTTON_SELECTOR = "button[data-testid='FHButton']:has-text('order now')"
    BUTTON_SELECTOR = "button[data-testid='FHButton'] >> text=/continue to checkout/i"

    def __init__(self, page: Page):
        super().__init__(page)

    def wait_for_page(self):
        print("⏳ Жду появления страницы Order Now...")
        self.page.wait_for_url("**/results/**", timeout=30000)
        return self

    def click_order_now(self):
        print("➡️ Скроллим до кнопки 'order now' и кликаем...")
        btn = self.page.locator(self.BUTTON_SELECTOR).first
        btn.scroll_into_view_if_needed()
        expect(btn).to_be_visible(timeout=20000)
        btn.click()
        print("✅ Кнопка 'order now' нажата")
        return self

    def wait_for_next_page(self):
        print("⏳ Жду перехода на страницу Checkout...")
        # Ждём, пока URL изменится на страницу checkout (или содержит /order)
        self.page.wait_for_url("**/order**", timeout=30000)
        print(f"✅ Перешли на страницу Checkout: {self.page.url}")
        return self


