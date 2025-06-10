import selenium.webdriver.support.expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver


class Question1:

    def __init__(self, driver):
        self.browser = driver

    def open_q1(self):
        self.browser.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/1/')

    def click_first_option(self):
        q1 = self.browser.find_element(By.XPATH, '//label[@data-test-slug="want_now_lose"]')
        q1.click()

    def click_second_option(self):
        q1 = self.browser.find_element(By.XPATH, '//label[@data-test-slug="want_now_gain"]')
        q1.click()

    def click_third_option(self):
        q1 = self.browser.find_element(By.XPATH, '//label[@data-test-slug="want_now_maintain"]')
        q1.click()

    def next_button_not_visible(self):
        q1 = self.browser.find_element(By.XPATH, '//button[@data-test="submit"]')
        return not q1.is_displayed()

    def get_answer_options_count(self):
        q1 = self.browser.find_elements(By.XPATH, '//ul[contains(@class, "answer-list")]/li')
        return len(q1)

    def get_header_text(self):
        q1 = WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located((By.XPATH, '//span[text()="What would you like to achieve?"]'))
        )
        return q1.text.strip()

    def get_question_number(self):
        q1 = self.browser.find_element(By.XPATH, '//span[contains(@class, "trial-sub-header__q-num")]/b')
        return q1.text.strip()

    def answer_first_option(self):
        self.open_q1()
        self.click_first_option()
