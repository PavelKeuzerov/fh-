from appium import webdriver
from appium.options.ios import XCUITestOptions

opts = XCUITestOptions()
opts.platformName = "iOS"
opts.platformVersion = "26.2"
opts.deviceName = "iPhone 16"
opts.udid = "2ED22DBF-47A9-43B0-B555-9BACBE382985"
opts.app = "/Users/kavichki/Downloads/FuturHealth.app"
opts.noReset = True

opts.set_capability("xcodeCommandTimeout", 60000)

driver = webdriver.Remote("http://localhost:4723", options=opts)

print("✅ Appium connected")
print(driver.page_source[:200])

driver.quit()
