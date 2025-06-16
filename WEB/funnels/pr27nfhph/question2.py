import time

import selenium.webdriver.support.expected_conditions as EC
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver
from WEB.funnels.base_page import BasePage


class Question2:

    def __init__(self, driver):
        self.browser = driver
        self.wait = WebDriverWait(driver, 15)


    def open_q2(self):
        self.driver.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/2/')

    def click_pear_shape(self):
        print("⏳ Waiting for pear shape option...")

        xpath_input = "//label[@data-test-slug='pear_shaped']//input"
        input_el = self.wait.until(
            EC.presence_of_element_located((By.XPATH, xpath_input))
        )

        print("👉 Ставим чекбокс + инициируем change-событие")
        self.browser.execute_script("""
            const input = arguments[0];
            input.checked = true;
            input.dispatchEvent(new Event('change', { bubbles: true }));
        """, input_el)

        print("👉 Скроллим к элементу перед кликом")
        self.browser.execute_script(
            "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", input_el
        )
        time.sleep(0.3)

        print("👉 Кликаем по родительскому label через JS (mouse events)")
        self.browser.execute_script("""
            const label = arguments[0].closest('label');
            if (label) {
                label.focus();
                label.dispatchEvent(new MouseEvent('mousedown', { bubbles: true }));
                label.dispatchEvent(new MouseEvent('mouseup', { bubbles: true }));
                label.click();
            }
        """, input_el)

        print("✅ Pear shape выбран через JS + клик")
