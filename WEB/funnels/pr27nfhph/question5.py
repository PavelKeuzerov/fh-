from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from WEB.conftest import driver
from WEB.funnels.base_page import BasePage


class Question5(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)

    def open_q4(self):
        self.driver.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/5/')

    def click_allergies_no(self):
        self._wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="medication_allergies_no"]')
        self.safe_click(locator)

    def click_allergies_yes(self):
        self._wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="medication_allergies_yes"]')
        self.safe_click(locator)

    def _wait_content_ready(self):
        self.dismiss_alert_if_present()
        print("⏳ Жду появление заголовка 'Do you have any allergies?' или выбранной опции...")
        self.wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'h3, .label-selected')))