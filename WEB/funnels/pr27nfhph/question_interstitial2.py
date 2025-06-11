import time

import selenium.webdriver.support.expected_conditions as EC

from selenium.common import TimeoutException, ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver
from WEB.funnels.base_page import BasePage


class QuestionInterstitial2(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)

    def open_interstitial2(self):
        self.driver .get('https://stage.kube.fh.co/new/funnels/pr27nfhph/interstitial_2/')
        self.dismiss_alert_if_present()

    def next_button_click(self):
        self.dismiss_alert_if_present()

        next_btn = self.wait.until(EC.element_to_be_clickable((
            By.XPATH, '//button[@data-test="submit" and normalize-space(text())="Next"]')))

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", next_btn)

        try:
            next_btn.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", next_btn)

