import time

from selenium.common import StaleElementReferenceException, ElementClickInterceptedException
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
        print("⏳ Жду кнопку 'Next'...")

        # Ждём кнопку и скроллим
        button_next = self.wait.until(
            EC.presence_of_element_located((By.XPATH, '//button[@data-test="submit"]'))
        )

        self.browser.execute_script("arguments[0].scrollIntoView({block: 'center'});", button_next)

        # Ждём исчезновения всех модалок/оверлеев, если такие появляются
        try:
            self.wait.until_not(
                EC.presence_of_element_located((By.CLASS_NAME, "modal-overlay"))
            )
        except:
            pass  # если нет overlay — ок

        time.sleep(0.5)  # Подождать окончания анимаций

        try:
            button_next.click()
            print("✅ Кнопка 'Next' нажата стандартно")
        except ElementClickInterceptedException:
            print("⚠️ Перекрыта")