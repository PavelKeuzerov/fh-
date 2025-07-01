from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver
from WEB.funnels.base_page import BasePage

class Question10(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)

    def open_q10(self):
        self.driver.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/10/')

    def click_nausea_yes(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="nausea_yes"]')
        self.safe_click(locator)

    def click_nausea_no(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="nausea_no"]')
        self.safe_click(locator)

    def click_nausea_not_sure(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="nausea_not_sure"]')
        self.safe_click(locator)