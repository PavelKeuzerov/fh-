from WEB.funnels.base_page import BasePage
from playwright.sync_api import expect

class Q38_AddToMyPlan(BasePage):

    BUTTON_ADD_PLAN = "button[data-testid='FHButton'] >> text=/add to my plan/i"
    START_1_MONTH_PLAN = "button[data-testid='FHButton']"
    NO_THANKS_3_MONTH_SELECTOR = "a:has-text(\"No, thanks I'll pay for 3-month bundle\")"

    def wait_for_page(self):
        print("⏳ Жду появления страницы ordered...")
        self.page.wait_for_url("**/order/**", timeout=60000)
        return self


    def click_my_plan(self):
        print("➡️ Ищу кнопку ")

        btn = self.page.locator(self.START_1_MONTH_PLAN)

        if btn.count() == 0:
            print("⚠️ Кнопка не найдена, скроллим вниз…")
            self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            self.page.wait_for_timeout(1500)
            btn = self.page.locator(self.START_1_MONTH_PLAN)

        if btn.count() == 0:
            raise Exception("❌ Кнопка  не найдена на странице!")

        btn = btn.first
        btn.scroll_into_view_if_needed()
        expect(btn).to_be_visible(timeout=15000)
        btn.click(force=True)

        print("✅ Кнопка 'Add to my plan' нажата")
        return self

    def wait_for_next_page(self):
        print("⏳ Жду редиректа на Checkout confirmation...")
        self.page.wait_for_url("**/order**", timeout=60000)
        print(f"✅ Перешли на страницу Checkout: {self.page.url}")
        return self
