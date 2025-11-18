from WEB.funnels.base_page import BasePage

class Q28_HearAboutUs(BasePage):
    OPTIONS = {
        "doctor": "Doctor",
        "friend": "Friend",
        "social_media": "Social Media",
    }

    def wait_for_page(self, url_part: str = None, timeout: int = 30000):
        if url_part:
            print(f"⏳ Жду страницу Hear About Us с частью URL {url_part}...")
            self.page.wait_for_url(f"**/{url_part}", timeout=timeout)
            print(f"✅ Страница Hear About Us открыта")
        self.page.wait_for_selector("label", state="visible", timeout=timeout)
        return self

    def select_option(self, option: str):
        print(f"🔹 Выбираем вариант '{option}'")
        self.page.locator(f'label:has-text("{self.OPTIONS[option]}")').click()
        print(f"✅ Вариант '{option}' выбран")
        return self

