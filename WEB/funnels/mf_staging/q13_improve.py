from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage


class Q13_improve:
    SLEEP = "sleep"
    OVERALL_HEALTH = "overall_health"
    ENERGY = "energy_levels"
    MOOD = "mood"
    SKIN_HAIR_NAIL = "skin_hair_nail_health"
    NERVE = "nerve_function"
    CELL_GROWTH = "cell_growth_and_repair"
    ALL = "all_of_the_above"

    def __init__(self, page: Page):
        self.page = page

    def select_improvements(self, choices: list[str]):
        """Выбирает один или несколько скрытых чекбоксов через label"""
        for choice in choices:
            label = self.page.locator(f'label[for="{choice}"]')
            label.wait_for(state="visible", timeout=5000)

            # Клик по label, чтобы JS сработал
            label.click()

            # Проверяем, что label реально выбран (aria-checked="true")
            assert label.get_attribute("aria-checked") == "true", f"{choice} не выбран"

        print(f"✅ Выбраны улучшения: {', '.join(choices)}")