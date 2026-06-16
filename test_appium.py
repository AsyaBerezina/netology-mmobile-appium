import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestChangeText:
    PACKAGE_NAME = "ru.netology.testing.uiautomator"
    MAIN_ACTIVITY = "ru.netology.testing.uiautomator.MainActivity"
    SHOW_TEXT_ACTIVITY = "ru.netology.testing.uiautomator.ShowTextActivity"
    TIMEOUT = 10

    @pytest.fixture(autouse=True)
    def setup_and_teardown(self):
        capabilities = {
            "platformName": "Android",
            "appium:automationName": "UiAutomator2",
            "appium:appPackage": self.PACKAGE_NAME,
            "appium:appActivity": self.MAIN_ACTIVITY,
            "appium:noReset": True,
            "appium:fullReset": False
        }

        self.driver = webdriver.Remote(
            command_executor='http://127.0.0.1:4723',
            options=UiAutomator2Options().load_capabilities(capabilities)
        )
        self.wait = WebDriverWait(self.driver, self.TIMEOUT)
        yield
        self.driver.quit()

    def get_element_by_id(self, resource_id):
        return self.wait.until(
            EC.presence_of_element_located(
                (By.ID, f"{self.PACKAGE_NAME}:id/{resource_id}")
            )
        )

    def clear_input(self):
        user_input = self.get_element_by_id("userInput")
        user_input.clear()

    def set_text(self, text):
        user_input = self.get_element_by_id("userInput")
        user_input.send_keys(text)

    def click_change_button(self):
        change_button = self.get_element_by_id("buttonChange")
        change_button.click()

    def click_activity_button(self):
        activity_button = self.get_element_by_id("buttonActivity")
        activity_button.click()

    def get_changed_text(self):
        text_view = self.get_element_by_id("textToBeChanged")
        return text_view.text

    def wait_for_activity(self, activity_name):
        self.wait.until(lambda driver: driver.current_activity == activity_name)

    def get_shown_text(self):
        text_view = self.wait.until(
            EC.presence_of_element_located(
                (By.ID, f"{self.PACKAGE_NAME}:id/text")
            )
        )
        return text_view.text

    def test_empty_and_blank_text_not_changed(self):
        original_text = self.get_changed_text()

        self.clear_input()
        self.click_change_button()

        current_text = self.get_changed_text()
        assert current_text == original_text, "Текст не должен измениться при пустом вводе"

        self.clear_input()
        self.set_text("   ")
        self.click_change_button()

        current_text = self.get_changed_text()
        assert current_text == original_text, "Текст не должен измениться при вводе только пробелов"

    def test_open_text_in_new_activity(self):
        test_text = "Netology Appium"

        self.clear_input()
        self.set_text(test_text)
        self.click_activity_button()

        self.wait_for_activity(self.SHOW_TEXT_ACTIVITY)
        shown_text = self.get_shown_text()
        assert shown_text == test_text, "Текст в новой Activity должен соответствовать введенному"
