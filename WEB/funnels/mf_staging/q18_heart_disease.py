from playwright.sync_api import Page, expect
from WEB.funnels.base_page import BasePage

class Q18_HeartDisease(BasePage):
    NO_HISTORY = "choice-0"
    I_AM_AFFECTED = "choice-1"
    MOTHER_AFFECTED = "choice-2"
    FATHER_AFFECTED = "choice-3"

    def __init__(self, page: Page):
        super().__init__(page)

    def select_history(self, choice: str):

        input_selector = f'input[id="{choice}"]'
        self.page.wait_for_selector(input_selector, state="attached", timeout=30000)
        self.page.evaluate(f'''
            const input = document.getElementById("{choice}");
            input.click();  // срабатывает как реальный клик
        ''')

        checked = self.page.evaluate(f'document.getElementById("{choice}").checked')
        assert checked, f"❌ Радио-кнопка {choice} не выбрана"
        print(f"✅ Выбран вариант {choice} через JS")

        self.page.wait_for_timeout(500)
