from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage


class Q13_improve(BasePage):
    SLEEP = "sleep"
    OVERALL_HEALTH = "overall_health"
    ENERGY = "energy_levels"
    MOOD = "mood"
    SKIN_HAIR_NAIL = "skin_hair_nail_health"
    NERVE = "nerve_function"
    CELL_GROWTH = "cell_growth_and_repair"
    ALL = "all_of_the_above"

    ALL_CHOICES = [
        SLEEP,
        OVERALL_HEALTH,
        ENERGY,
        MOOD,
        SKIN_HAIR_NAIL,
        NERVE,
        CELL_GROWTH,
        ALL,
    ]

    def __init__(self, page: Page):
        super().__init__(page)

    def select_improvements(self, choices: list[str] | str):
        """Выбирает чекбоксы улучшений.
        Можно передать список значений или строку 'all' для выбора всех вариантов.
        """
        if choices == "all":
            choices = self.ALL_CHOICES
        elif isinstance(choices, str):
            choices = [choices]

        selected_labels = []
        for choice in choices:
            selector = f'label[for="{choice}"]'
            self.safe_wait_for_selector(selector, timeout=5000)
            label = self.page.locator(selector)
            label.click()

            # Проверка, что чекбокс выбран
            input_elem = label.locator("input")
            assert input_elem.get_attribute("checked") is not None or label.get_attribute(
                "aria-checked") == "true", f"{choice} не выбран"
            selected_labels.append(choice)

        print(f"✅ Выбраны улучшения: {', '.join(selected_labels)}")
