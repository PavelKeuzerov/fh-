from selenium.common import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver
from WEB.funnels.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class Question13(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)

    def open_q13(self):
        self.driver.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/13/')

    def click_comorbidity_none(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="comorbidity_none"]')
        self.safe_click(locator)

    def click_comorbidity_gallbladder(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="comorbidity_gallbladder"]')
        self.safe_click(locator)

    def click_improve_mood(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="comorbidity_alcohol"]')
        self.safe_click(locator)

    def next_button_click(self):
        self.dismiss_alert_if_present()

        next_btn = self.wait.until(EC.element_to_be_clickable((
            By.XPATH, '//button[@data-test="submit" and normalize-space(text())="Next"]')))

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", next_btn)

        try:
            next_btn.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", next_btn)