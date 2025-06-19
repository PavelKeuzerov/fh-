
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from WEB.conftest import driver
from WEB.funnels.base_page import BasePage


class Question6(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)

    def open_q6(self):
        self.driver.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/6/')

    def click_know_never(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="know_about_medications_never"]')
        self.safe_click(locator)

    def click_know_not_much(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="know_about_medications_not_much"]')
        self.safe_click(locator)

    def click_know_medications(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="know_about_medications_know"]')
        self.safe_click(locator)
