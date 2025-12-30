"""
Driver Factory for creating and managing Appium driver instances
"""
from appium import webdriver
from appium.options.android import UiAutomator2Options
from config import Config


class DriverFactory:
    """Factory class for creating Appium driver instances"""

    @staticmethod
    def create_driver():
        """
        Create and return an Appium WebDriver instance

        Returns:
            webdriver: Appium WebDriver instance
        """
        options = UiAutomator2Options()
        options.load_capabilities(Config.ANDROID_CAPS)

        driver = webdriver.Remote(
            Config.APPIUM_SERVER,
            options=options
        )

        driver.implicitly_wait(Config.IMPLICIT_WAIT)

        return driver

    @staticmethod
    def quit_driver(driver):
        """
        Quit the driver instance

        Args:
            driver: Appium WebDriver instance to quit
        """
        if driver:
            driver.quit()
