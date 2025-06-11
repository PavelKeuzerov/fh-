import selenium.webdriver.support.expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from WEB.conftest import driver

class QuestionDateBirth:

    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 10)
        self.browser = driver

    def open_q3_db(self):
        self.browser.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/trial_step/?r=bd')

    def input_dp(self):
        print("⏳ Жду поле ввода даты рождения...")
        wait = WebDriverWait(self.browser, 10)
        input_el = wait.until(EC.visibility_of_element_located((By.ID, "dob")))
        print("✅ Поле найдено!")

        input_el.clear()
        input_el.send_keys("11-11-1987")

    def next_button_click(self):
        button_next = self.browser.find_element(By.XPATH, '//button[@data-test="submit"]')
        button_next.click()

    def check_tearDown(self):
        button_next_tearDown = self.browser.find_element(By.XPATH, '//button[@data-test="submit"]')
        button_next_tearDown.click()
        error_message = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(text(), 'Please enter your date of birth')]") ))
        assert error_message is not None, "Expected an error message when the date field is empty."


