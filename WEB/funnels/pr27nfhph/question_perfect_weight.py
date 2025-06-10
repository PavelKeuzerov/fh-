from selenium.common import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver
import selenium.webdriver.support.expected_conditions as EC

class QuestionPerfectWeight:

    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 10)
        self.browser = driver

    def open_pw(self):
        self.browser.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/trial_step/?r=gl')

    def input_perfect_weight(self, value="77"):
        locator = (
            By.XPATH,
            "//span[normalize-space()='Kg.']/preceding-sibling::input[@placeholder='100' and @type='number']"
        )

        input_elem = self.wait.until(EC.element_to_be_clickable(locator))

        try:
            input_elem.clear()
            input_elem.send_keys(value)
        except StaleElementReferenceException:
            # Если элемент устарел — ищем заново
            input_elem = self.wait.until(EC.element_to_be_clickable(locator))
            input_elem.clear()
            input_elem.send_keys(value)

    def next_button_click(self):
        button_next = self.browser.find_element(By.XPATH, '//button[@data-test="submit"]')
        button_next.click()