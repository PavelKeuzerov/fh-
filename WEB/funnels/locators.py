from playwright.sync_api import Page

class Common:
    NEXT_BTN = 'a[data-action-main-button], button[data-action-main-button], button[data-test="submit"]'

    @classmethod
    def click_next(cls, page: Page, timeout: int = 30000):
        next_btn = page.locator(cls.NEXT_BTN)

        next_btn.wait_for(state="visible", timeout=timeout)
        next_btn.scroll_into_view_if_needed()
        page.wait_for_function(
            """
            btn => {
                if (!btn) return false;
                if (btn.disabled !== undefined) return !btn.disabled;
                return btn.getAttribute("aria-disabled") === "false";
            } """,
            arg=next_btn.element_handle(),
            timeout=timeout
        )
        old_url = page.url

        try:
            next_btn.click()
        except Exception:
            page.evaluate(
                'document.querySelector("[data-action-main-button=\'true\'], button[data-test=\'submit\']").click()'
            )

        page.wait_for_function(
            "old => window.location.href !== old",
            arg=old_url,
            timeout=timeout
        )
        page.wait_for_load_state("domcontentloaded")



    #
    # @classmethod
    # def click_next(cls, page: Page, timeout: int = 30000):
    #     next_btn = page.locator(cls.NEXT_BTN)
    #
    #     next_btn.wait_for(state="visible", timeout=timeout)
    #     next_btn.scroll_into_view_if_needed()
    #
    #     handle = next_btn.element_handle()
    #     is_disabled = page.evaluate('el => el.disabled', handle)
    #     if is_disabled:
    #         raise AssertionError("Кнопка Next есть, но disabled")
    #
    #     old_url = page.url
    #
    #     try:
    #         next_btn.click()
    #         print("➡️ Next нажата")
    #     except Exception:
    #         print("⚠️ JS click (fallback)")
    #         page.evaluate(
    #             'document.querySelector("[data-action-main-button=\'true\'], button[data-test=\'submit\']").click()'
    #         )
    #
    #     page.wait_for_function(
    #         "old => window.location.href !== old",
    #         arg=old_url,
    #         timeout=timeout
    #     )
    #     print(f"🔄 URL сменился: {old_url} → {page.url}")
    #
    #     page.wait_for_load_state("domcontentloaded")


