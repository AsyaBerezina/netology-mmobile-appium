from appium.webdriver.common.appiumby import AppiumBy


class MobileObjects:

    def __init__(self, driver):
        self._driver = driver
        platform = driver.capabilities.get("platformName", "").lower()

        if platform == "android":
            pkg = "ru.netology.testing.uiautomator:id/"
            self.user_input = driver.find_element(AppiumBy.ID, pkg + "userInput")
            self.button_change = driver.find_element(AppiumBy.ID, pkg + "buttonChange")
            self.button_activity = driver.find_element(AppiumBy.ID, pkg + "buttonActivity")
            self.text_to_be_changed = driver.find_element(AppiumBy.ID, pkg + "textToBeChanged")
        elif platform == "ios":
            pass  # локаторы для iOS

    def get_shown_text(self):
        platform = self._driver.capabilities.get("platformName", "").lower()
        if platform == "android":
            return self._driver.find_element(
                AppiumBy.ID, "ru.netology.testing.uiautomator:id/text"
            )
        return None
