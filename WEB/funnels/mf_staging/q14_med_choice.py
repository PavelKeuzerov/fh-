# from playwright.sync_api import Page
# from WEB.funnels.base_page import BasePage
#
# class Q14_med_choice(BasePage):
#
#     WEGO_PEN = "choice-4"
#     ZEPB_VIAL = "choice-5"
#     OZEM_INJ = "choice-6"
#     GLP1_INJECTION = "choice-1"
#     GLP1_GIP_PILL = "choice-2"
#     GLP1_PILL = "choice-3"
#     NOT_SURE = "choice-0"
#
#     def __init__(self, page: Page):
#         super().__init__(page)
#
#     def select_medication(self, choice_id: str):
#         selector = f'label[for="{choice_id}"]'
#         fallback = f'label:has(input[id="{choice_id}"])'
#
#         locator = self.page.locator(selector)
#         if locator.count() == 0:
#             locator = self.page.locator(fallback)
#
#         locator.wait_for(state="visible", timeout=15000)
#
#         for attempt in range(5):
#             locator.scroll_into_view_if_needed()
#             self.page.wait_for_timeout(150)
#             locator.click(force=True)
#
#             input_locator = self.page.locator(f'input[id="{choice_id}"]')
#             if input_locator.is_checked():
#                 return
#             self.page.wait_for_timeout(200)

from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q14_med_choice(BasePage):

    WEGO_PEN = "choice-4"
    ZEPB_VIAL = "choice-5"
    OZEM_INJ = "choice-6"
    GLP1_INJECTION = "choice-1"
    GLP1_GIP_PILL = "choice-2"
    GLP1_PILL = "choice-3"
    NOT_SURE = "choice-0"

    MED_UI_MAP = {
        WEGO_PEN: "Wego Pen SMD",
        ZEPB_VIAL: "Zepb Vial SMD",
        OZEM_INJ: "Ozem Injection SMD",
        GLP1_INJECTION: "GLP-1 Injection OL",
        GLP1_GIP_PILL: "GLP1-GIP Pill OL",
        GLP1_PILL: "GLP1 Pill OL",
        NOT_SURE: "Not Sure OL",
    }

    def __init__(self, page: Page):
        super().__init__(page)
        self.selected_med: str | None = None

    def select_medication(self, choice_id: str):
        selector = f'label[for="{choice_id}"]'
        fallback = f'label:has(input[id="{choice_id}"])'

        locator = self.page.locator(selector)
        if locator.count() == 0:
            locator = self.page.locator(fallback)

        locator.wait_for(state="visible", timeout=15000)

        for attempt in range(5):
            locator.scroll_into_view_if_needed()
            self.page.wait_for_timeout(150)
            locator.click(force=True)

            input_locator = self.page.locator(f'input[id="{choice_id}"]')
            if input_locator.is_checked():
                self.selected_med = self.MED_UI_MAP.get(choice_id, choice_id)
                return
            self.page.wait_for_timeout(200)





