from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage
from WEB.funnels.locators import Common


class Q2_difficult(BasePage):

    # Селектор для варианта второго вопроса
    CHOICE_HUNGER_CRAVINGS = 'label[for="Dealing with hunger/cravings"]'

    def __init__(self, page: Page):
        super().__init__(page)

    # Ждём появления второго вопроса
    def open_q2(self):
        # Ждём, пока появится нужный вариант
        self.safe_wait_for_selector(self.CHOICE_HUNGER_CRAVINGS, timeout=10000)
        print("🌐 Открыт Q2: Dealing with hunger/cravings")

    # Выбор варианта
    def choice_hunger_cravings(self):
        self.safe_click(self.CHOICE_HUNGER_CRAVINGS)
        print("✅ Выбран вариант 'Dealing with hunger/cravings'")
        Common.click_next(self.page)