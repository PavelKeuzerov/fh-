from WEB.funnels.base_page import BasePage

class Q32_Progress(BasePage):
    PROGRESS_BAR = 'div.bg-(--peach)'
    PROGRESS_TEXT = 'div.flex.justify-between span.font-extrabold'

    def wait_for_completion(self, timeout: int = 60000):
        self.page.wait_for_function(
            """(selector) => document.querySelector(selector)?.innerText.includes('100%')""",
            arg=self.PROGRESS_TEXT,
            timeout=timeout
        )
        return self

    def wait_for_next_page(self, url_part: str = "approval", timeout: int = 10000):
        self.page.wait_for_url(f"**/{url_part}**", timeout=timeout)
        return self
