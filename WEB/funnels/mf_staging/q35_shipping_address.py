import time
from playwright.sync_api import Page
from WEB.funnels.base_page import BasePage


class Q35_ShippingAddress(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        self.page = page
        self.frame = page  # по умолчанию основной документ
        self.address_input = None
        self.city_input = None
        self.state_select = None
        self.postal_input = None
        self.submit_button = None

    def wait_for_checkout_page(self, timeout=45000):
        """Ждём, пока прогрузится Checkout и появится поле адреса"""
        print("⏳ Ждём перехода на Checkout page...")
        self.page.wait_for_url("**/order**", timeout=timeout)
        print("✅ Страница Checkout загружена")

        start = time.time()
        while time.time() - start < timeout / 1000:
            try:
                # Проверяем iframe Stripe
                for frame in self.page.frames:
                    locator = frame.locator("#Field-addressLine1Input")
                    if locator.count() > 0 and locator.is_visible():
                        self.frame = frame
                        self.address_input = locator
                        self.city_input = frame.locator("#Field-localityInput")
                        self.state_select = frame.locator("#Field-administrativeAreaInput")
                        self.postal_input = frame.locator("#Field-postalCodeInput")
                        self.submit_button = frame.locator("button:has-text('Continue')")
                        print(f"✅ Поле адреса найдено внутри iframe: {frame.url}")
                        return self

                # Проверка на основном документе
                if self.page.locator("#Field-addressLine1Input").is_visible():
                    self.frame = self.page
                    self.address_input = self.page.locator("#Field-addressLine1Input")
                    self.city_input = self.page.locator("#Field-localityInput")
                    self.state_select = self.page.locator("#Field-administrativeAreaInput")
                    self.postal_input = self.page.locator("#Field-postalCodeInput")
                    self.submit_button = self.page.locator("button:has-text('Continue')")
                    print("✅ Поле адреса появилось на основной странице")
                    return self

            except Exception as e:
                print(f"⚠️ Ошибка при проверке поля адреса: {e}")

            time.sleep(0.5)

        raise Exception("❌ Поле адреса не появилось на странице Checkout")

    def fill_address(self, address: str):
        """Заполняем адрес с выбором из автокомплита Stripe"""
        print(f"⏳ Вводим адрес: {address}")
        self.wait_for_checkout_page()

        self.address_input.click()
        self.address_input.fill(address)

        # Ждём автокомплит внутри iframe
        autocomplete_div = self.frame.locator("#autocomplete-search div").first
        try:
            autocomplete_div.wait_for(state="visible", timeout=10000)
            autocomplete_div.click(force=True)
            print("✅ Адрес выбран из автокомплита")
        except Exception:
            # Если автокомплит не появился, оставляем вручную
            print("⚠️ Автокомплит не появился, используем введённый адрес")
            self.address_input.fill(address)

        # Дополнительно проверяем, что поле реально заполнено
        if not self.address_input.input_value():
            print("⚠️ Адресное поле пустое, вводим вручную ещё раз")
            self.address_input.fill(address)

        return self

    def fill_optional_fields(self, city: str, state: str, postal: str):
        """Заполняем город, штат и почтовый индекс"""
        print(f"⏳ Заполняем город: {city}, штат: {state}, почтовый индекс: {postal}")
        self.city_input.fill(city)
        self.state_select.select_option(state)
        self.postal_input.fill(postal)
        return self

    def submit_address(self):
        print("🔍 Нажимаем Continue to Payment...")
        btn = self.page.locator("button:has-text('Continue to Payment')").first
        btn.wait_for(state="visible", timeout=15000)
        btn.click()

        # Вместо expect_navigation ждём iframe Stripe
        self.page.wait_for_selector("iframe[name^='__privateStripeFrame']", timeout=30000)
        print("✅ Переход к оплате завершён, Stripe iframe появился")
        return self











