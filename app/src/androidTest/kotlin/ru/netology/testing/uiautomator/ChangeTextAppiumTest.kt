package ru.netology.testing.uiautomator

import androidx.test.ext.junit.runners.AndroidJUnit4
import io.appium.java_client.AppiumBy
import io.appium.java_client.android.AndroidDriver
import io.appium.java_client.android.options.UiAutomator2Options
import org.junit.After
import org.junit.Assert.*
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import org.openqa.selenium.WebDriver
import org.openqa.selenium.support.ui.WebDriverWait
import java.net.URL
import java.time.Duration

@RunWith(AndroidJUnit4::class)
class ChangeTextAppiumTest {

    private lateinit var driver: AndroidDriver
    private lateinit var wait: WebDriverWait
    private val packageName = "ru.netology.testing.uiautomator"
    private val textToSet = "Netology"

    @Before
    fun setup() {
        val capabilities = UiAutomator2Options()
            .setPlatformName("Android")
            .setAutomationName("UiAutomator2")
            .setAppPackage(packageName)
            .setAppActivity(".MainActivity")
            .setNoReset(true)
            .setFullReset(false)

        driver = AndroidDriver(URL("http://127.0.0.1:4723"), capabilities)
        wait = WebDriverWait(driver, Duration.ofSeconds(10))
    }

    @After
    fun teardown() {
        driver.quit()
    }

    @Test
    fun testEmptyAndBlankTextNotChanged() {
        val originalText = getElementById("textToBeChanged").text

        clearInput()
        clickChangeButton()

        var currentText = getElementById("textToBeChanged").text
        assertEquals(originalText, currentText)

        clearInput()
        setText("   ")
        clickChangeButton()

        currentText = getElementById("textToBeChanged").text
        assertEquals(originalText, currentText)
    }

    @Test
    fun testOpenTextInNewActivity() {
        clearInput()
        setText(textToSet)
        clickActivityButton()

        wait.until { driver.currentActivity() == ".ShowTextActivity" }
        val shownText = getElementById("text").text
        assertEquals(textToSet, shownText)
    }

    private fun getElementById(resourceId: String) =
        wait.until {
            driver.findElement(AppiumBy.id("$packageName:id/$resourceId")
        }

    private fun clearInput() {
        getElementById("userInput").clear()
    }

    private fun setText(text: String) {
        getElementById("userInput").sendKeys(text)
    }

    private fun clickChangeButton() {
        getElementById("buttonChange").click()
    }

    private fun clickActivityButton() {
        getElementById("buttonActivity").click()
    }
}
