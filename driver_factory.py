from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import chromedriver_autoinstaller


def create_driver(headless: bool = False):
    chromedriver_autoinstaller.install()

    options = Options()
    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")

    return webdriver.Chrome(options=options)