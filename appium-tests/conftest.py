import pytest
from appium import webdriver
from appium.options import UiAutomator2Options

APPIUM_URL = "http://127.0.0.1:4723"


@pytest.fixture
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.app_package = "ru.netology.testing.uiautomator"
    options.app_activity = ".MainActivity"
    options.no_reset = True

    appium_driver = webdriver.Remote(APPIUM_URL, options=options)
    appium_driver.implicitly_wait(10)
    yield appium_driver
    appium_driver.quit()
