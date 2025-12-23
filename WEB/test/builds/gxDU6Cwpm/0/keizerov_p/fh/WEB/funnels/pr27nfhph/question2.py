import time

import selenium.webdriver.support.expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver


class Question2:

    def __init__(self, driver):
        self.browser = driver
        self.wait = WebDriverWait(driver, 15)

    def open_q2(self):
        self.browser.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/2/')

    from selenium.webdriver.common.by import By
    from selenium.webdriver.support import expected_conditions as EC

    def click_pear_shape(self):
        print("⏳ Waiting for pear shape option...")

        xpath_input = "//label[@data-test-slug='pear_shaped']//input"
        input_el = self.wait.until(
            EC.presence_of_element_located((By.XPATH, xpath_input))
        )

        # Программно ставим чекбокс + событие
        self.browser.execute_script("""
            const input = arguments[0];
            input.checked = true;
            input.dispatchEvent(new Event('change', { bubbles: true }));
        """, input_el)
        print("✅ Pear shape selected via JS with change event")

        # Дополнительно кликаем
        self.browser.execute_script("arguments[0].click();", input_el)
        print("✅ Pear shape selected via JS")

        # ⏳ Ожидаем переход — появление поля роста
        print("⏳ Жду появления следующего шага (input height)...")
        self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//input[@type='number' and @placeholder='170']")
            )
        )
        print("✅ Следующий шаг загружен")