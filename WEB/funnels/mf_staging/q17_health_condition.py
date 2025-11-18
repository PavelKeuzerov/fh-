from playwright.sync_api import Page

from WEB.funnels.base_page import BasePage


class Q17_HealthConditions(BasePage):
    NONE = "risk_health_none"
    HYPERTENSION = "risk_health_hypertension"
    OSTEOARTHRITIS = "risk_health_osteoarthritis"
    GALLBLADDER_DISEASE = "risk_health_gallbladder_disease"
    GESTATIONAL_DIABETES = "risk_health_gestational_diabetes"
    INSULIN_RESISTANCE = "risk_health_insulin_resistance"
    HYPOTHYROIDISM = "risk_health_hypothyroidism"
    INFERTILITY = "risk_health_infertility"
    CHRONIC_KIDNEY_DISEASE = "risk_health_chronic_kidney_disease"
    NASH = "risk_health_nash"

    def __init__(self, page: Page):
        super().__init__(page)

    def select_health_conditions(self, choices: list[str]):
        for choice in choices:
            label = self.page.locator(f'label[for="{choice}"]')
            label.wait_for(state="visible", timeout=15000)  # ждём, пока label станет видимым
            label.click()  # кликаем по label, а не по скрытому input
            # можно проверить состояние через aria-checked
            assert label.get_attribute("aria-checked") == "true", f"{choice} не выбран"
        print(f"✅ Выбраны состояния: {', '.join(choices)}")