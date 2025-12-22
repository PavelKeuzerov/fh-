from WEB.funnels.base_page import BasePage
from utils.fake_user import generate_user

class Q33_UserInfo(BasePage):
    FULL_NAME_INPUT = 'input[placeholder="First Last"]'
    EMAIL_INPUT = 'input[placeholder="Your Email"]'
    SUBMIT_BUTTON = 'button:has-text("View results")'
    PHONE_INPUT = 'input[placeholder="+1 (201) 555-0123"]'

    def wait_for_page(self, url_part: str = "approval", timeout: int = 30000):
        print(f"⏳ Жду страницу User Info (URL содержит '{url_part}')...")
        self.page.wait_for_url(f"**/{url_part}**", timeout=timeout)
        self.page.wait_for_selector(self.FULL_NAME_INPUT, state="visible", timeout=timeout)
        print("✅ Страница User Info открыта")
        return self

    # def fill_user_info(self, phone: str = "+12015550123"):
    #     user = generate_user()
    #
    #     print(f"🔹 Вводим имя: {user['full_name']}")
    #     self.page.locator(self.FULL_NAME_INPUT).fill(user["full_name"])
    #
    #     print(f"🔹 Вводим email: {user['email']}")
    #     self.page.locator(self.EMAIL_INPUT).fill(user["email"])
    #
    #     print(f"🔹 Вводим телефон: {phone}")
    #     phone_input = self.page.locator(self.PHONE_INPUT)
    #     phone_input.click()
    #     phone_input.evaluate("el => el.value = ''")
    #     for char in phone:
    #         phone_input.press(char)
    #
    #     return self

    def fill_user_info(self, phone: str = "+12015550123"):
        user = generate_user()

        # Ввод полного имени "как с клавиатуры"
        full_name_input = self.page.locator(self.FULL_NAME_INPUT)
        full_name_input.click()
        full_name_input.fill("")  # очищаем
        for char in user["full_name"]:
            full_name_input.press(char)

        # Ввод email
        email_input = self.page.locator(self.EMAIL_INPUT)
        email_input.click()
        email_input.fill("")  # очищаем
        for char in user["email"]:
            email_input.press(char)

        # Ввод телефона (фиксированный)
        phone_input = self.page.locator(self.PHONE_INPUT)
        phone_input.click()
        phone_input.fill("")  # очищаем
        for char in phone:
            phone_input.press(char)

        return self

    def submit(self):
        self.page.evaluate("""
            () => {
                const form = document.querySelector('form');
                if (form) form.requestSubmit();
            }
        """)
        self.page.wait_for_url("**/results/**", timeout=60000)
        print("✅ Результаты загружены")
        return self

    def wait_for_results_page(self, timeout=60000):
        print("⏳ Жду страницу результатов после отправки...")
        self.page.wait_for_url("**/results/**", timeout=timeout)
        return self

