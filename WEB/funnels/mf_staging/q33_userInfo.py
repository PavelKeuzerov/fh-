from WEB.funnels.base_page import BasePage

class Q33_UserInfo(BasePage):
    FULL_NAME_INPUT = 'input[placeholder="First Last"]'
    EMAIL_INPUT = 'input[placeholder="Your Email"]'
    PHONE_INPUT = 'input[placeholder="+1 (201) 555-0123"]'
    SUBMIT_BUTTON = 'button:has-text("View results")'

    # URL = "https://futurhealth-staging.web.app/approval?surveySessionId=36d777b4-1f79-48d9-9bba-51507fb95230&affid=&moonSessionId=&redirect_source=mega-funnel&posthog_session_id=019a90dc-6f27-744e-8c74-0e99159d5a03&posthog_distinct_id=019a90dc-6f28-7635-a449-6b198ab7a947"

    def wait_for_page(self, url_part: str = "approval", timeout: int = 30000):

        # self.page.goto(self.URL)

        """Ждем загрузки страницы User Info"""
        print(f"⏳ Жду страницу User Info (URL содержит '{url_part}')...")
        self.page.wait_for_url(f"**/{url_part}**", timeout=timeout)
        self.page.wait_for_selector(self.FULL_NAME_INPUT, state="visible", timeout=timeout)
        print("✅ Страница User Info открыта")
        return self

    def fill_user_info(self, full_name: str, email: str, phone: str):
        print(f"🔹 Вводим имя: {full_name}")
        self.page.locator(self.FULL_NAME_INPUT).fill(full_name)

        print(f"🔹 Вводим email: {email}")
        self.page.locator(self.EMAIL_INPUT).fill(email)

        print(f"🔹 Вводим телефон: {phone}")
        phone_input = self.page.locator(self.PHONE_INPUT)

        # Клик, чтобы активировать маску
        phone_input.click()

        # Очистка — обычный .fill() здесь НЕ сработает
        phone_input.evaluate("el => el.value = ''")

        # Ввод цифр по одной (маска сама подставит +1 (...)
        for char in phone:
            phone_input.press(char)

        return self

    def submit(self):
        print("➡️ Сабмитим форму через JS (надёжно)")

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
        print(f"✅ Перешли на страницу результатов: {self.page.url}")
        return self

