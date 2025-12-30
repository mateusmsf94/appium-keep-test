"""
Pytest configuration and fixtures
"""
import pytest
from utils import DriverFactory


@pytest.fixture(scope='function')
def driver():
    """
    Fixture to create and quit driver for each test

    Yields:
        webdriver: Appium WebDriver instance
    """
    from appium.webdriver.common.appiumby import AppiumBy
    import time

    driver_instance = DriverFactory.create_driver()

    # Ensure Google Keep is in foreground
    driver_instance.activate_app('com.google.android.keep')
    time.sleep(3)  # Wait for app to fully load

    # Navigate to home screen before yielding (dismiss any dialogs/bottom sheets)
    for _ in range(8):
        # First check for and dismiss any bottom sheets
        try:
            driver_instance.find_element(AppiumBy.ID, "com.google.android.keep:id/design_bottom_sheet")
            driver_instance.back()
            time.sleep(0.5)
            continue
        except:
            pass

        # Check if FAB is visible (indicates home screen)
        try:
            driver_instance.find_element(AppiumBy.ID, "com.google.android.keep:id/speed_dial_create_close_button")
            # Also verify notes list is visible (true home screen)
            try:
                driver_instance.find_element(AppiumBy.ID, "com.google.android.keep:id/notes")
                # We're on home screen, check speed dial is not open
                try:
                    driver_instance.find_element(AppiumBy.ID, "com.google.android.keep:id/new_note_button")
                    # Speed dial is open, close it by pressing back
                    driver_instance.back()
                    time.sleep(0.5)
                    continue
                except:
                    # Speed dial not open, we're good
                    break
            except:
                # Notes list not visible, might be in editor, press back
                driver_instance.back()
                time.sleep(0.5)
                continue
        except:
            # FAB not found, press back
            driver_instance.back()
            time.sleep(0.5)
            # Re-activate app in case we went to launcher
            driver_instance.activate_app('com.google.android.keep')
            time.sleep(1)

    yield driver_instance

    # Navigate back to home screen after test
    try:
        for _ in range(5):
            try:
                # Try to find FAB button (indicates we're on home screen)
                driver_instance.find_element(AppiumBy.ID, "com.google.android.keep:id/speed_dial_create_close_button")
                break  # Found it, we're home
            except:
                # Not on home, press back
                driver_instance.back()
                time.sleep(0.5)
    except:
        pass

    DriverFactory.quit_driver(driver_instance)


@pytest.fixture(scope='session')
def driver_session():
    """
    Fixture to create and quit driver for entire test session

    Yields:
        webdriver: Appium WebDriver instance
    """
    driver_instance = DriverFactory.create_driver()
    yield driver_instance
    DriverFactory.quit_driver(driver_instance)


def pytest_html_report_title(report):
    """Customize HTML report title"""
    report.title = "Google Keep - Appium Test Report"
