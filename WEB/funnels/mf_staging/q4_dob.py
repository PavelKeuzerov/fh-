from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage


class Q4_dob(BasePage):
    DOB_INPUT = "#dob"

    def __init__(self, page: Page):
        super().__init__(page)

    def enter_dob(self, date_value="11-11-1987"):
        # Ждём появления поля
        self.safe_wait_for_selector(self.DOB_INPUT)

        # Ввод даты через JS, чтобы сработали все слушатели событий
        self.page.eval_on_selector(
            self.DOB_INPUT,
            f"""el => {{
                el.value = '{date_value}';
                el.dispatchEvent(new Event('input', {{ bubbles: true }}));
                el.dispatchEvent(new Event('change', {{ bubbles: true }}));
                el.dispatchEvent(new Event('blur', {{ bubbles: true }}));
            }}"""
        )

        # Небольшая пауза для срабатывания JS
        self.page.wait_for_timeout(300)

        print(f"✅ Введена дата рождения: {date_value}")