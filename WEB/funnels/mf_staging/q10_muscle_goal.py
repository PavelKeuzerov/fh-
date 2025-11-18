from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q10_muscle_goal(BasePage):
    # Варианты ответов
    BUILD_STRENGTH_AND_MUSCLE = "build_strength_and_muscle_while_i_lose_fat_simultaneously"
    MAINTAIN_MUSCLE = "maintain_my_muscle_while_i_lose_weight"
    WEIGHT_FIRST = "focus_on_weight_loss_first_and_then_muscle_later"
    DONT_CARE = "i_dont_care_about_my_muscle_at_all"

    def __init__(self, page: Page):
        super().__init__(page)

    def select_goal(self, value: str):
        """Выбирает цель по мышцам/жиру (кликаем по label)"""
        label = self.page.locator(f'label:has(input[value="{value}"])')
        self.safe_wait_for_selector(f'label:has(input[value="{value}"])')
        label.click()
        print(f"✅ Выбрана цель: {value}")