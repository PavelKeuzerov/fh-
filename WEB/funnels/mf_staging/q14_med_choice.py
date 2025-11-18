from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q14_med_choice(BasePage):
    """Вопрос: выбор медикамента (Name Brand / Other GLP-1 Options)"""

    # Варианты
    WEGO_PEN = "choice-4"
    ZEPB_VIAL = "choice-5"
    OZEM_INJ = "choice-6"
    GLP1_INJECTION = "choice-1"
    GLP1_GIP_PILL = "choice-2"
    GLP1_PILL = "choice-3"
    NOT_SURE = "choice-0"

    def __init__(self, page: Page):
        super().__init__(page)

    def select_medication(self, choice_id: str):
        """Выбирает один из радио-вариантов по id"""
        selector = f'label[for="{choice_id}"]'
        self.safe_wait_for_selector(selector)
        label = self.page.locator(selector)
        label.click(force=True)
        print(f"✅ Выбран вариант: {choice_id}")