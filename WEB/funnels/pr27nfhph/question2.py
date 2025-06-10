import selenium.webdriver.support.expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver


class Question2:

    def __init__(self, driver):
        self.browser = driver
        self.wait = WebDriverWait(driver, 10)

    def open_q2(self):
        self.browser.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/2/')

    def click_pear_shape(self):
        self.wait.until(EC.presence_of_element_located((
            By.XPATH, "//label[@data-test-slug='pear_shaped']"
        )))
        pear_shape = self.wait.until(EC.element_to_be_clickable((
            By.XPATH, "//label[@data-test-slug='pear_shaped']"
        )))
        pear_shape.click()
