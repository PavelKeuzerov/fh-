from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver
from WEB.funnels.base_page import BasePage

class Question8(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)

    def open_q8(self):
        self.driver.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/8/')

    def click_muscle_lose_fat_simultaneously(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="muscle_lose_fat_simultaneously"]')
        self.safe_click(locator)

    def click_muscle_maintain(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="muscle_maintain"]')
        self.safe_click(locator)

    def click_muscle_later_weight_loss_first(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="muscle_later_weight_loss_first"]')
        self.safe_click(locator)

    def click_muscle_do_not_care(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="muscle_do_not_care"]')
        self.safe_click(locator)