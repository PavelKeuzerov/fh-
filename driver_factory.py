from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import chromedriver_autoinstaller


def create_driver(headless: bool = False):
    # ✅ Установка ChromeDriver (если не установлен)
    chromedriver_autoinstaller.install()

    options = Options()

    # === Headless режим ===
    if headless:
        options.add_argument("--headless=new")  # ✅ Новый headless с поддержкой Chrome 109+
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--force-device-scale-factor=1")  # помогает с layout'ом
        options.add_argument("--disable-blink-features=AutomationControlled")
    else:
        # === Обычный (видимый) режим ===
        options.add_argument("--start-maximized")

    # === Общие флаги для стабильности ===
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-infobars")

    # === Защита от "детекта бота" ===
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    # ✅ Инициализация драйвера
    driver = webdriver.Chrome(options=options)

    # === Убираем navigator.webdriver ===
    driver.execute_cdp_cmd(
        "Page.addScriptToEvaluateOnNewDocument",
        {
            "source": """
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                });
            """
        }
    )

    return driver
