
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from WEB.conftest import driver
from WEB.funnels.base_page import BasePage


class Question7(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)

    def open_q7(self):
        self.driver.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/7/')

    def click_max_comfortable(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="needles_max_comfortable"]')
        self.safe_click(locator)

    def click_comfortable(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="needles_comfortable"]')
        self.safe_click(locator)

    def click_little_uncomfortable(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="needles_little_uncomfortable"]')
        self.safe_click(locator)

    def click_not_comfortable(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="needles_not_comfortable"]')
        self.safe_click(locator)