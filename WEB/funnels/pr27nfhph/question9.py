from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver
from WEB.funnels.base_page import BasePage

class Question9(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)

    def open_q9(self):
        self.driver.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/9/')

    def click_side_effects_not_concerned(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="side_effects_not_concerned"]')
        self.safe_click(locator)

    def click_side_effects_somewhat_concerned(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="side_effects_somewhat_concerned"]')
        self.safe_click(locator)

    def click_side_effects_very_concerned(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="side_effects_very_concerned"]')
        self.safe_click(locator)