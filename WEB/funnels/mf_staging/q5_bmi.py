from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage

class Q5_bmi(BasePage):
    FEET_INPUT = "#feet"
    INCHES_INPUT = "#inches"
    WEIGHT_INPUT = "#weight"

    def enter_bmi(self, feet="5", inches="5", weight="222"):
        # Ждём поля роста
        print(f"⏳ Жду элемент: {self.FEET_INPUT}")
        self.page.wait_for_selector(self.FEET_INPUT, state="visible", timeout=15000)
        print(f"✅ Найден: {self.FEET_INPUT}")
        self.page.fill(self.FEET_INPUT, feet)

        # Ждём поля дюймов
        print(f"⏳ Жду элемент: {self.INCHES_INPUT}")
        self.page.wait_for_selector(self.INCHES_INPUT, state="visible", timeout=15000)
        print(f"✅ Найден: {self.INCHES_INPUT}")
        self.page.fill(self.INCHES_INPUT, inches)

        # Ждём поля веса
        print(f"⏳ Жду элемент: {self.WEIGHT_INPUT}")
        self.page.wait_for_selector(self.WEIGHT_INPUT, state="visible", timeout=15000)
        print(f"✅ Найден: {self.WEIGHT_INPUT}")
        self.page.fill(self.WEIGHT_INPUT, weight)

        print(f"✅ Введены значения BMI: {feet} ft, {inches} in, {weight} lbs")

# from time import sleep
# from playwright.sync_api import Page
# from WEB.funnels.base_page import BasePage
#
#
# class Q5_bmi(BasePage):
#     FEET_INPUT = "#feet"
#     INCHES_INPUT = "#inches"
#     WEIGHT_INPUT = "#weight"
#
#     def _save_failure_debug(self, name: str):
#         """Сохраняет скриншот и HTML для диагностики при ошибке."""
#         screenshot = f"error_{name}.png"
#         html_file = f"error_{name}.html"
#         try:
#             self.page.screenshot(path=screenshot, full_page=True)
#         except Exception as e:
#             print(f"⚠️ Не удалось сохранить скриншот: {e}")
#         try:
#             html = self.page.content()
#             with open(html_file, "w", encoding="utf-8") as f:
#                 f.write(html)
#         except Exception as e:
#             print(f"⚠️ Не удалось сохранить HTML: {e}")
#         print(f"❌ Debug saved: {screenshot}, {html_file}")
#
#     def _verify_input_value(self, selector: str, expected: str) -> bool:
#         """Проверяет реальное значение инпута (value)."""
#         try:
#             # input_value() иногда бросает если элемент нестабилен — поэтому в try
#             actual = self.page.locator(selector).input_value()
#         except Exception:
#             # fallback: get_attribute
#             actual = self.page.locator(selector).get_attribute("value") or ""
#         print(f"   → проверка {selector}: actual='{actual}' expected='{expected}'")
#         return str(actual) == str(expected)
#
#     def _set_field_with_fallbacks(self, selector: str, value: str, attempts: int = 3):
#         """
#         Многоступенчатая установка значения:
#          1) click + fill
#          2) dblclick + keyboard.type
#          3) click(force=True) + fill
#          4) JS set value + dispatch input/change
#         После каждого шага — проверка input_value.
#         """
#         last_exc = None
#         for attempt in range(1, attempts + 1):
#             try:
#                 print(f"⏳ Попытка {attempt} установить {selector} = '{value}'")
#                 self.page.wait_for_selector(selector, state="visible", timeout=15000)
#
#                 locator = self.page.locator(selector)
#                 locator.scroll_into_view_if_needed()
#
#                 # 1) обычный click + fill
#                 try:
#                     locator.click()
#                     locator.fill(value)
#                     sleep(0.05)
#                     if self._verify_input_value(selector, value):
#                         print(f"✅ Установлено (click+fill) {selector} = {value}")
#                         return
#                 except Exception as e:
#                     print(f"  ⚠️ click+fill не сработал: {e}")
#
#                 # 2) double click + keyboard.type (надёжнее для масок)
#                 try:
#                     locator.click()
#                     locator.dblclick()
#                     # clear by select all (mac/windows differences)
#                     # send Ctrl+A / Cmd+A then type
#                     # Using keyboard to be explicit
#                     self.page.keyboard.press("Meta+a")  # macOS (Cmd+A)
#                     self.page.keyboard.press("Control+a")  # if on linux/windows this will be ignored on mac
#                     # small pause then type
#                     self.page.keyboard.type(str(value))
#                     sleep(0.05)
#                     if self._verify_input_value(selector, value):
#                         print(f"✅ Установлено (dblclick+keyboard) {selector} = {value}")
#                         return
#                 except Exception as e:
#                     print(f"  ⚠️ dblclick+keyboard не сработал: {e}")
#
#                 # 3) force click + fill
#                 try:
#                     locator.click(force=True)
#                     locator.fill(value)
#                     sleep(0.05)
#                     if self._verify_input_value(selector, value):
#                         print(f"✅ Установлено (force click+fill) {selector} = {value}")
#                         return
#                 except Exception as e:
#                     print(f"  ⚠️ force click+fill не сработал: {e}")
#
#                 # 4) JS fallback: прямой set + события
#                 try:
#                     self.page.evaluate(
#                         """(sel, val) => {
#                             const el = document.querySelector(sel);
#                             if (!el) return false;
#                             el.focus?.();
#                             el.value = val;
#                             el.dispatchEvent(new Event('input', { bubbles: true }));
#                             el.dispatchEvent(new Event('change', { bubbles: true }));
#                             el.blur?.();
#                             return true;
#                         }""",
#                         selector,
#                         value,
#                     )
#                     sleep(0.05)
#                     if self._verify_input_value(selector, value):
#                         print(f"✅ Установлено (JS) {selector} = {value}")
#                         return
#                 except Exception as e:
#                     print(f"  ⚠️ JS fallback не сработал: {e}")
#
#                 # небольшой wait перед следующей попыткой
#                 sleep(0.12)
#
#             except Exception as e:
#                 last_exc = e
#                 print(f"⚠️ Ошибка во время установки {selector}: {e}")
#                 sleep(0.2)
#
#         # Если дошли сюда — не получилось
#         self._save_failure_debug(selector.strip("#").replace(".", "_"))
#         raise AssertionError(f"❌ Не удалось установить значение для {selector}='{value}' после {attempts} попыток. Последняя ошибка: {last_exc}")
#
#     def enter_bmi(self, feet="5", inches="5", weight="222"):
#         print(f"⏳ Жду элемент: {self.FEET_INPUT}")
#         self.page.wait_for_selector(self.FEET_INPUT, state="visible", timeout=15000)
#         print(f"✅ Найден: {self.FEET_INPUT}")
#
#         # Обязательно ставим маленькую паузу перед заполнением — иногда HUD/animation мешает
#         sleep(0.05)
#         self._set_field_with_fallbacks(self.FEET_INPUT, str(feet))
#
#         print(f"⏳ Жду элемент: {self.INCHES_INPUT}")
#         self.page.wait_for_selector(self.INCHES_INPUT, state="visible", timeout=15000)
#         self._set_field_with_fallbacks(self.INCHES_INPUT, str(inches))
#
#         print(f"⏳ Жду элемент: {self.WEIGHT_INPUT}")
#         self.page.wait_for_selector(self.WEIGHT_INPUT, state="visible", timeout=15000)
#         self._set_field_with_fallbacks(self.WEIGHT_INPUT, str(weight))
#
#         # проверяем финально, что все поля заполнены
#         if not self._verify_input_value(self.FEET_INPUT, str(feet)):
#             self._save_failure_debug("feet_final")
#             raise AssertionError("FEET_INPUT не заполнен корректно в конце метода.")
#         if not self._verify_input_value(self.INCHES_INPUT, str(inches)):
#             self._save_failure_debug("inches_final")
#             raise AssertionError("INCHES_INPUT не заполнен корректно в конце метода.")
#         if not self._verify_input_value(self.WEIGHT_INPUT, str(weight)):
#             self._save_failure_debug("weight_final")
#             raise AssertionError("WEIGHT_INPUT не заполнен корректно в конце метода.")
#
#         print(f"✅ Введены значения BMI: {feet} ft, {inches} in, {weight} lbs")

