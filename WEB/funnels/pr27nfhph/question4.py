import time

from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from WEB.conftest import driver
from WEB.funnels.base_page import BasePage


class Question4(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)

    def open_q4(self):
        self.driver.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/4/')

    def click_option_yes(self):
        self._wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="medications_take_yes"]')
        self.safe_click(locator)

    def click_option_no(self):
        self._wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="medications_take_no"]')
        self.safe_click(locator)

    def _wait_content_ready(self):
        self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, 'h3, .label-selected'))
        )
