import selenium.webdriver.support.expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver

class QuestionHeightWeight:

    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 10)
        self.browser = driver

    def open_hw(self):
        self.browser.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/trial_step/?r=wh')

    def input_height(self):
        height = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//div[contains(@class, 'input-field__text-row')]//input[@type='number']")
            )
        )
        height.clear()
        height.send_keys("177")

    def input_weight(self):
        weight = self.browser.find_element(By.XPATH, "//label[normalize-space(text())='Current weight (kg.)']/following::input[@type='number'][1]")
        weight.clear()
        weight.send_keys("99")

    def next_button_click(self):
        button_next = self.browser.find_element(By.XPATH, '//button[@data-test="submit"]')
        button_next.click()

