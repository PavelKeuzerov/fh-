from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage
import time

class Q37_Account(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    def enter_password_and_submit(self):
        print("⏳ Ждём появления поля пароля...")
        password_input = self.page.locator("input[type='password'][data-path='password']")
        password_input.wait_for(state="visible", timeout=30000)

        password = "111111"  # твой валидный пароль
        print(f"🔐 Вводим пароль: {password}")
        password_input.fill(password)

        # важный триггер — blur
        self.page.keyboard.press("Tab")
        time.sleep(0.3)

        submit_button = self.page.locator("button[data-testid='FHButton']")
        submit_button.wait_for(state="visible", timeout=15000)

        print("⏳ Ждём, пока кнопка станет активной...")

        for i in range(40):  # до 20 секунд
            if submit_button.is_enabled():
                print("✅ Кнопка активирована!")
                break

            print(f"...кнопка всё ещё disabled ({i})")
            time.sleep(0.5)

        else:
            print("\n❌ Кнопка НЕ активировалась!\n")
            print("HTML кнопки:")
            print(submit_button.evaluate("el => el.outerHTML"))
            raise Exception("Кнопка остаётся disabled. Причина выше ↑")

        print("👉 Кликаем по кнопке...")
        with self.page.expect_navigation(timeout=45000):
            submit_button.click()

        print("🎉 Аккаунт успешно создан")
        return self


