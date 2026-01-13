from playwright.async_api import Page

from WEB.funnels.base_page import BasePage

class Q41_Appointment(BasePage):
    SCHEDULE_URL = "**/create-appointment/schedule"
    TIME_BUTTONS = "[data-testid='select-time-button']"
    CONTINUE_BUTTON = "button[data-testid='FHButton']"

    def __init__(self, page):
        super().__init__(page)
        self.selected_appointment_time: str | None = None

    def wait_for_page(self, timeout: int = 30000):
        self.page.wait_for_url(self.SCHEDULE_URL, timeout=timeout)
        return self

    def reserve_first_available_time(self, timeout: int = 30000):
        self.wait_for_page(timeout)

        time_buttons = self.page.locator(self.TIME_BUTTONS)
        time_buttons.first.wait_for(state="visible", timeout=timeout)

        first_time = time_buttons.first
        first_time.scroll_into_view_if_needed()
        self.page.wait_for_timeout(100)
        self.selected_appointment_time = first_time.inner_text().strip()
        first_time.click()

        self.page.wait_for_timeout(300)
        continue_button = self.page.locator(self.CONTINUE_BUTTON)
        continue_button.wait_for(state="visible", timeout=timeout)
        continue_button.scroll_into_view_if_needed()
        continue_button.click()
        self.page.wait_for_timeout(1000)

        return self
