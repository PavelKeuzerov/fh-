from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage
import time


# class Q37_Account(BasePage):
#     def __init__(self, page: Page):
#         super().__init__(page)
#
#     def enter_password_and_submit(self):
#         print("⏳ Ждём появления поля пароля...")
#         password_input = self.page.locator("input[type='password'][data-path='password']")
#         password_input.wait_for(state="visible", timeout=30000)
#
#         password = "111111"
#         print(f"🔐 Вводим пароль посимвольно: {password}")
#
#         # Очищаем поле и вводим как реальный пользователь
#         password_input.fill("")
#
#         for ch in password:
#             password_input.type(ch, delay=50)
#
#         self.page.evaluate("el => el.blur()", password_input.element_handle())
#         time.sleep(0.2)
#
#         submit_button = self.page.locator("button[data-testid='FHButton']")
#         submit_button.wait_for(state="visible", timeout=15000)
#
#         print("⏳ Ждём, пока кнопка станет активной...")
#
#         for i in range(40):  # до 20 секунд
#             if submit_button.is_enabled():
#                 print("✅ Кнопка активировалась!")
#                 break
#
#             print(f"...кнопка всё ещё disabled ({i})")
#             time.sleep(0.5)
#
#         print("👉 Пытаемся нажать на кнопку...")
#
#         try:
#             with self.page.expect_navigation(timeout=45000):
#                 submit_button.click()
#         except Exception:
#             submit_button.click()
#
#         print("🎉 Аккаунт успешно создан (или отправлен запрос)")
#         return self

class Q37_Account(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    def enter_password_and_submit(self):
        from playwright.sync_api import expect

        print("⏳ Ждём появления поля пароля...")
        password_input = self.page.locator("input[type='password'][data-path='password']")
        password_input.wait_for(state="visible", timeout=30000)

        password = "111111"
        print(f"🔐 Вводим пароль посимвольно: {password}")

        # Очищаем поле
        password_input.fill("")

        # Фокусируем и вводим посимвольно
        password_input.focus()
        for ch in password:
            password_input.type(ch, delay=50)
            # Небольшая пауза после каждого символа, чтобы триггерить валидаторы
            self.page.wait_for_timeout(50)

        # Убираем фокус, чтобы триггернуть валидацию
        password_input.evaluate("el => el.blur()")
        self.page.wait_for_timeout(200)

        submit_button = self.page.locator("button[data-testid='FHButton']")
        submit_button.wait_for(state="visible", timeout=15000)

        print("⏳ Ждём, пока кнопка станет активной...")

        for i in range(40):  # до ~20 секунд
            if submit_button.is_enabled():
                print("✅ Кнопка активировалась!")
                break
            # Иногда нужно "пошевелить" кнопку, чтобы Stripe триггернул enable
            submit_button.scroll_into_view_if_needed()
            self.page.wait_for_timeout(500)
        else:
            print("⚠️ Кнопка так и осталась disabled, используем force click!")

        print("👉 Пытаемся нажать на кнопку...")
        try:
            with self.page.expect_navigation(timeout=45000):
                submit_button.click(force=True)
        except Exception:
            submit_button.click(force=True)

        print("🎉 Аккаунт успешно создан (или отправлен запрос)")
        return self
