from selenium.common import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver
from WEB.funnels.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class Question11(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)

    def open_q11(self):
        self.driver.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/11/')

    def click_improve_overall_health(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="improve_overall_health"]')
        self.safe_click(locator)

    def click_improve_energy_levels(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="improve_energy_levels"]')
        self.safe_click(locator)

    def click_improve_mood(self):
        self.wait_content_ready()
        locator = (By.CSS_SELECTOR, 'label[data-test-slug="improve_mood"]')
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