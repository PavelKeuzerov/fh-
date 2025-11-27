# from WEB.funnels.base_page import BasePage
# from playwright.sync_api import expect
#
# class Q38_AddToMyPlan(BasePage):
#     BUTTON_SELECTOR = "button[data-testid='FHButton'] >> text=/add to my plan/i"
#
#     def wait_for_page(self):
#         print("⏳ Жду появления страницы Upsell...")
#         self.page.wait_for_url("**/order/upsell**", timeout=60000)
#         return self
#
#     def click_add_to_my_plan(self):
#         print("➡️ Ищу кнопку 'Add to my plan'...")
#
#         btn = self.page.locator(self.BUTTON_SELECTOR)
#
#         if btn.count() == 0:
#             print("⚠️ Кнопка не найдена, скроллим вниз…")
#             self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
#             self.page.wait_for_timeout(1500)
#
#         btn = self.page.locator(self.BUTTON_SELECTOR)
#         if btn.count() == 0:
#             raise Exception("❌ Кнопка 'Add to my plan' не найдена на странице!")
#
#         btn = btn.first
#         btn.scroll_into_view_if_needed()
#         expect(btn).to_be_visible(timeout=15000)
#         btn.click()
#
#         print("✅ Кнопка 'Add to my plan' нажата")
#         return self
#
#     def wait_for_next_page(self):
#         print("⏳ Жду редиректа на Checkout confirmation...")
#         self.page.wait_for_url("**/order**", timeout=60000)
#         print(f"✅ Перешли на страницу Checkout: {self.page.url}")
#         return self


from WEB.funnels.base_page import BasePage
from playwright.sync_api import expect

class Q38_AddToMyPlan(BasePage):
    BUTTON_SELECTOR = "button[data-testid='FHButton'] >> text=/add to my plan/i"

    def wait_for_page(self):
        print("⏳ Жду появления страницы Upsell...")
        self.page.wait_for_url("**/order/upsell**", timeout=60000)
        return self

    def click_add_to_my_plan(self):
        print("➡️ Ищу кнопку 'Add to my plan'...")

        btn = self.page.locator(self.BUTTON_SELECTOR)

        if btn.count() == 0:
            print("⚠️ Кнопка не найдена, скроллим вниз…")
            self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            self.page.wait_for_timeout(1500)
            btn = self.page.locator(self.BUTTON_SELECTOR)

        if btn.count() == 0:
            raise Exception("❌ Кнопка 'Add to my plan' не найдена на странице!")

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
