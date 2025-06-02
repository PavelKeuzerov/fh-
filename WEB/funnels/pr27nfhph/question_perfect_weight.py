from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver
import selenium.webdriver.support.expected_conditions as EC

class QuestionPerfectWeight:

    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 10)
        self.browser = driver

    def open_pw(self):
        self.browser.get('https://fh.co/new/funnels/pr27nfhph/trial_step/?r=gl')

    def input_perfect_weight(self):
        self.wait.until(EC.presence_of_element_located((
            By.XPATH,
            "//span[normalize-space()='Kg.']/preceding-sibling::input[@placeholder='100' and @type='number']"
        )))

        perfect_weight = self.browser.find_element(
            By.XPATH,
            "//span[normalize-space()='Kg.']/preceding-sibling::input[@placeholder='100' and @type='number']"
        )
        perfect_weight.clear()
        perfect_weight.send_keys("77")

    def next_button_click(self):
        button_next = self.browser.find_element(By.XPATH, '//button[@data-test="submit"]')
        button_next.click()