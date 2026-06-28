from mobile_objects import MobileObjects


class TestChangeText:

    def test_empty_text_not_changed(self, driver):
        objects = MobileObjects(driver)
        original_text = objects.text_to_be_changed.text

        objects.user_input.clear()
        objects.button_change.click()
        assert objects.text_to_be_changed.text == original_text

        objects.user_input.clear()
        objects.user_input.send_keys("   ")
        objects.button_change.click()
        assert objects.text_to_be_changed.text == original_text

    def test_open_text_in_new_activity(self, driver):
        text_to_set = "Netology"
        objects = MobileObjects(driver)

        objects.user_input.clear()
        objects.user_input.send_keys(text_to_set)
        objects.button_activity.click()

        assert objects.get_shown_text().text == text_to_set
