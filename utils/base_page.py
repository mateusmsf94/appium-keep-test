"""
Base Page class with common methods for all page objects
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from appium.webdriver.common.appiumby import AppiumBy
from config import Config


class BasePage:
    """Base class for all page objects"""

    def __init__(self, driver):
        """
        Initialize the base page

        Args:
            driver: Appium WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    def find_element(self, locator):
        """
        Find and return a single element

        Args:
            locator: Tuple of (By, locator_string)

        Returns:
            WebElement: Found element
        """
        try:
            return self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            raise NoSuchElementException(f"Element not found: {locator}")

    def find_elements(self, locator):
        """
        Find and return multiple elements

        Args:
            locator: Tuple of (By, locator_string)

        Returns:
            list: List of WebElements
        """
        try:
            return self.wait.until(EC.presence_of_all_elements_located(locator))
        except TimeoutException:
            return []

    def click(self, locator):
        """
        Click on an element

        Args:
            locator: Tuple of (By, locator_string)
        """
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def send_keys(self, locator, text):
        """
        Send keys to an element

        Args:
            locator: Tuple of (By, locator_string)
            text: Text to send
        """
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """
        Get text from an element

        Args:
            locator: Tuple of (By, locator_string)

        Returns:
            str: Element text
        """
        element = self.find_element(locator)
        return element.text

    def is_displayed(self, locator, timeout=None):
        """
        Check if element is displayed

        Args:
            locator: Tuple of (By, locator_string)
            timeout: Optional timeout override

        Returns:
            bool: True if element is displayed, False otherwise
        """
        try:
            wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def wait_for_element_to_disappear(self, locator, timeout=None):
        """
        Wait for an element to disappear

        Args:
            locator: Tuple of (By, locator_string)
            timeout: Optional timeout override

        Returns:
            bool: True if element disappeared, False otherwise
        """
        try:
            wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
            wait.until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def scroll_to_element(self, locator):
        """
        Scroll to an element

        Args:
            locator: Tuple of (By, locator_string)
        """
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def go_back(self):
        """Press the back button"""
        self.driver.back()

    def press_back_until_home(self, max_attempts=3):
        """Press back button until we reach home screen"""
        from appium.webdriver.common.appiumby import AppiumBy
        for _ in range(max_attempts):
            try:
                # Check if FAB button is visible (indicates home screen)
                self.driver.find_element(AppiumBy.ID, "com.google.android.keep:id/speed_dial_create_close_button")
                return True
            except:
                self.driver.back()
                import time
                time.sleep(0.5)
        return False
