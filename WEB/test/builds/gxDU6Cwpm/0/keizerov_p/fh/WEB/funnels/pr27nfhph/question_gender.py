import selenium.webdriver.support.expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver

class QuestionGender:

    def __init__(self, driver):
        self.browser = driver

    def open_q2_gd(self):
        self.browser.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/trial_step/?r=gd')

    def click_gd_male(self):
        gd_male = self.browser.find_element(By.XPATH, '//label[@for="male"]')
        gd_male.click()

    def click_gd_female(self):
        gd_female = self.browser.find_element(By.XPATH, '//label[@for="female"]')
        gd_female.click()

    def get_gender_count(self):
        gd_count = self.browser.find_element(By.XPATH, '//div[@class="question-three__q-questions"]')
        radio_button = gd_count.find_elements(By.XPATH, ".//input[@type='radio']")
        return len(radio_button)

    def get_question_number(self):
        q2 = self.browser.find_element(By.XPATH, '//span[contains(@class, "trial-sub-header__q-num")]/b')
        return q2.text.strip()

    def answer_male(self):
        self.open_q2_gd()
        self.click_gd_male()
