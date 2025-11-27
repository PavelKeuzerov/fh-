from playwright.sync_api import Page

from WEB.funnels.base_page import BasePage


class Q15_comorbidity(BasePage):
    NONE = "none"
    PREDIABETES = "prediabetes"
    SLEEP_APNEA = "sleep_apnea"
    HIGH_CHOLESTEROL = "high_cholesterol"
    ACID_REFLUX = "acid_reflux"
    PCOS = "pcos"
    LIVER_DISEASE = "liver_disease"
    URINARY_STRESS_INCONTINENCE = "urinary_stress_incontinence"
    ASTHMA = "asthma"
    LOW_TESTOSTERONE = "low_testosterone"

    def __init__(self, page: Page):
        super().__init__(page)

    def select_comorbidity(self, choices: list[str]):
        for choice in choices:
            label = self.page.locator(f'label[for="{choice}"]')
            label.wait_for(state="visible", timeout=15000)

            label.click()

            assert label.get_attribute("aria-checked") == "true", f"{choice} не выбран"

        print(f"✅ Выбраны состояния: {', '.join(choices)}")