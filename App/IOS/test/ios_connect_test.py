import pytest
from appium import webdriver
from appium.options.ios import XCUITestOptions

@pytest.mark.appium
def test_ios_connect(appium_driver):
    print("✅ Appium connected")
    print(appium_driver.page_source[:200])
