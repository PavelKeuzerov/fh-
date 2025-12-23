import time

import selenium.webdriver.support.expected_conditions as EC
from selenium.common import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver

class QuestionHeightWeight:

    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 15)
        self.browser = driver

    def open_hw(self):
        self.browser.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/trial_step/?r=wh')

    def input_height(self):
        print("⏳ Жду поле ввода роста...")
        height = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//input[@type='number' and @placeholder='170']")
            )
        )
        print("✅ Поле height найдено")
        height.clear()
        height.send_keys("177")
        print("✅ Ввёл рост")

    def input_height_and_weight(self, height_val="177", weight_val="99"):
        print("⏳ Жду два поля ввода (рост и вес)...")

        inputs = self.wait.until(
            EC.presence_of_all_elements_located((
                By.XPATH, "//input[@type='number' and contains(@class, 'input-field__input-text')]"
            ))
        )

        if len(inputs) < 2:
            raise Exception("❌ Не найдено два числовых поля для роста и веса")

        print("✅ Найдены оба поля!")

        height_input, weight_input = inputs[0], inputs[1]

        height_input.clear()
        height_input.send_keys(height_val)
        print(f"✅ Рост {height_val} введён")

        weight_input.clear()
        weight_input.send_keys(weight_val)
        print(f"✅ Вес {weight_val} введён")

    def next_button_click(self):
        print("⏳ Жду кнопку 'Next'...")

        # Ждём кнопку и скроллим
        button_next = self.wait.until(
            EC.presence_of_element_located((By.XPATH, '//button[@data-test="submit"]'))
        )

        self.browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", button_next)

        # Ждём исчезновения всех модалок/оверлеев, если такие появляются
        try:
            self.wait.until_not(
                EC.presence_of_element_located((By.CLASS_NAME, "modal-overlay"))
            )
        except:
            pass  # если нет overlay — ок

        time.sleep(0.5)  # Подождать окончания анимаций

        try:
            button_next.click()
            print("✅ Кнопка 'Next' нажата стандартно")
        except ElementClickInterceptedException:
            print("⚠️ Перекрыта")