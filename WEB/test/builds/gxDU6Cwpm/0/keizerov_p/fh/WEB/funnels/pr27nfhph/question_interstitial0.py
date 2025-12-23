
import selenium.webdriver.support.expected_conditions as EC
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver
from WEB.funnels.base_page import BasePage


class QuestionInterstitial0(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)

    def open_interstitial0(self):
        self.driver .get('https://stage.kube.fh.co/new/funnels/pr27nfhph/interstitial_0/')
        self.dismiss_alert_if_present()

    def next_button_click(self):
        self.dismiss_alert_if_present()

        next_btn = self.wait.until(EC.element_to_be_clickable((
            # By.XPATH, "//button[@data-test='submit' and normalize-space()='Next']")))
            By.CSS_SELECTOR, "button[data-test='submit']")))
        next_btn.click()
        self.dismiss_alert_if_present()

        try:
            self.wait.until(EC.url_contains("/question/2/"))
        except TimeoutException:
            current_url = self.driver.current_url
            raise TimeoutException(f"Переход на '/question/2/' не выполнен. Текущий URL: {current_url}")
