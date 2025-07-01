from selenium.common import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver
from WEB.funnels.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class Question12(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)

    def open_q12(self):
        self.driver.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/12/')

    def click_diabetes_type_2_yes(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="diabetes_type_2_yes"]')
        self.safe_click(locator)

    def click_diabetes_type_2_no(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="diabetes_type_2_no"]')
        self.safe_click(locator)