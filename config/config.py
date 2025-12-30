"""
Configuration file for Appium Google Keep tests
"""
import os


class Config:
    """Base configuration for Google Keep tests"""

    # Appium Server
    APPIUM_SERVER = os.getenv('APPIUM_SERVER', 'http://localhost:4723')

    # Android Capabilities
    ANDROID_CAPS = {
        'platformName': 'Android',
        'automationName': 'UiAutomator2',
        'deviceName': os.getenv('DEVICE_NAME', 'Android Emulator'),
        'appPackage': 'com.google.android.keep',
        'appActivity': '.activities.BrowseActivity',
        'noReset': True,  # Don't reset app state between tests
        'fullReset': False,
        'newCommandTimeout': 300,
        'autoGrantPermissions': True,
    }

    # Test timeouts
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 20

    # Test data
    TEST_EMAIL = os.getenv('TEST_EMAIL', 'test@example.com')
