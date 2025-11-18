from WEB.funnels.base_page import BasePage

class Q29_MostExcited(BasePage):
    OPTIONS = {
        "lowest_price": "Lowest Price",
        "more_weight_loss": "More Weight Loss",
        "no_office_visit": "No Office Visit",
        "ai_nutritionist": "AI Nutritionist",
        "all_of_the_above": "All of the Above",
    }

    def wait_for_page(self, url_part: str = None, timeout: int = 30000):
        if url_part:
            print(f"⏳ Жду страницу Most Excited с частью URL {url_part}...")
            self.page.wait_for_url(f"**/{url_part}", timeout=timeout)
            print(f"✅ Страница Most Excited открыта")
        self.page.wait_for_selector("label", state="visible", timeout=timeout)
        return self

    def select_options(self, *options: str):
        for opt in options:
            print(f"🔹 Выбираем вариант '{opt}'")
            self.page.locator(f'label:has-text("{self.OPTIONS[opt]}")').click()
            print(f"✅ Вариант '{opt}' выбран")
        return self
