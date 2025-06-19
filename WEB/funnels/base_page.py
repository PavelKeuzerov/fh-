import time

from selenium.common.exceptions import NoAlertPresentException, TimeoutException, ElementClickInterceptedException, \
    StaleElementReferenceException, WebDriverException, NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
import selenium.webdriver.support.expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def dismiss_alert_if_present(self):
        try:
            WebDriverWait(self.driver, 3).until(EC.alert_is_present())
            alert = self.driver.switch_to.alert
            print(f"⚠️ Обнаружено всплывающее окно: {alert.text}")
            alert.dismiss()
        except TimeoutException:
            pass
        except NoAlertPresentException:
            pass

    def safe_click(self, locator, retries: int = 2):
        try:
            print(f"⏳ Жду, пока элемент станет кликабельным: {locator}")
            element = self.wait.until(EC.element_to_be_clickable(locator))

            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            time.sleep(0.2)  # Небольшая задержка на рендер

            print("🖱 Пытаемся кликнуть обычным способом...")
            element.click()
            print("✅ Клик выполнен")
            return

        except (TimeoutException, ElementClickInterceptedException, StaleElementReferenceException) as e:
            print(f"⚠️ Проблема с обычным кликом ({type(e).__name__}), пробую через JS: {locator}")

            for attempt in range(retries):
                try:
                    element = self.driver.find_element(*locator)
                    self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                    time.sleep(0.2)

                    # Инициируем mouse-клик через JS
                    self.driver.execute_script("""
                        const elem = arguments[0];
                        const event = new MouseEvent('click', {
                            view: window,
                            bubbles: true,
                            cancelable: true
                        });
                        elem.dispatchEvent(event);
                    """, element)
                    print("✅ Клик через JS успешен")
                    return

                except (NoSuchElementException, StaleElementReferenceException) as js_err:
                    print(f"❌ JS-клик не удался (попытка {attempt + 1}/{retries}): {type(js_err).__name__}")
                    time.sleep(0.5)

            # После неудачных попыток — сохраняем отладку
            print(f"❌ Не удалось кликнуть даже через JS: {locator}. Сохраняю отладочную информацию...")
            self.driver.save_screenshot("debug_safe_click.png")
            with open("debug_safe_click.html", "w", encoding="utf-8") as f:
                f.write(self.driver.page_source)
            raise Exception(f"❌ Failed to click element {locator}")

    def wait_content_ready(self):
        self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, 'h3, .label-selected'))
        )