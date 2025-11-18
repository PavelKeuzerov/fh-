from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q8_conditions(BasePage):
    # Все варианты условий
    NONE = "diagnosed_conditions_none"
    CURRENTLY_PREGNANT = "diagnosed_conditions_pregnant"
    PLANNING_PREGNANCY = "diagnosed_conditions_planning_pregnancy"
    BREASTFEEDING = "diagnosed_conditions_nursing"
    KIDNEY_DISEASE = "diagnosed_conditions_kidney_disease"
    LIVER_DISEASE = "diagnosed_conditions_liver_disease"
    ANOREXIA_BULIMIA = "diagnosed_conditions_anorexia_bulimia"
    SUICIDAL_THOUGHTS = "diagnosed_conditions_suicidal"
    ACTIVE_CANCER = "diagnosed_conditions_cancer"
    ORGAN_TRANSPLANT = "diagnosed_conditions_organ_transplant"
    PANCREATITIS = "diagnosed_conditions_pancreatitis"
    TYPE1_DIABETES = "diagnosed_conditions_type1_diabetes"
    INSULIN_USE = "diagnosed_conditions_insulin_use"
    DIABETIC_RETINOPATHY = "diabetic_retinopathy"
    THYROID_CYST = "thyroid_cyst"
    SEVERE_GI_CONDITION = "diagnosed_conditions_severe_gastrointestinal_condition"

    def __init__(self, page: Page):
        super().__init__(page)

    def select_condition(self, condition_id: str):
        """Отмечает один чекбокс по его id"""
        checkbox_label = self.page.locator(f'label[for="{condition_id}"]')
        self.safe_wait_for_selector(f'label[for="{condition_id}"]')
        checkbox_label.click()
        print(f"✅ Отмечен чекбокс: {condition_id}")

    def select_multiple_conditions(self, condition_ids: list[str]):
        """Отмечает несколько чекбоксов"""
        for cid in condition_ids:
            self.select_condition(cid)