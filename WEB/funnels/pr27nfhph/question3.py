import datetime
import time

from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from WEB.conftest import driver
from WEB.funnels.base_page import BasePage


class Question3(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 20)

    def open_q3(self):
        self.driver.get('https://stage.kube.fh.co/new/funnels/pr27nfhph/question/3/')

    def click_first_no(self):
        print("⏳ Жду кнопку 'No' на вопросе про приём медикаментов...")

        # Наиболее надёжный локатор — сам <input type="radio">
        locator_input = (By.CSS_SELECTOR, 'label[data-test-slug="taking_weight_loss_med_no"] input[type="radio"]')
        locator_label = (By.CSS_SELECTOR, 'label[data-test-slug="taking_weight_loss_med_no"]')

        try:
            # Дожидаемся, пока input появится в DOM
            input_el = self.wait.until(EC.presence_of_element_located(locator_input))
            label_el = self.driver.find_element(*locator_label)

            # Скроллим к элементу (в центр)
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", label_el)
            self.driver.execute_script("window.scrollBy(0, -150);")  # offset вверх
            time.sleep(0.3)

            # Пробуем обычный безопасный клик по label
            try:
                self.safe_click(locator_label)
            except Exception as click_error:
                print("⚠️ Обычный клик не сработал, пробуем через JS по input...")
                self.driver.execute_script("arguments[0].click();", input_el)

            print("✅ Клик по 'No' выполнен")

        except Exception as e:
            print("❌ Не найден элемент 'taking_weight_loss_med_no'. Сохраняю отладочную информацию...")
            print(f"❌ URL в момент ошибки: {self.driver.current_url}")

            raise Exception("❌ Не найден элемент 'taking_weight_loss_med_no' даже через JS.") from e