"""
Note Page - Note creation and editing screen
"""
from appium.webdriver.common.appiumby import AppiumBy
from utils import BasePage


class NotePage(BasePage):
    """Page object for Note creation/editing screen"""

    # Locators
    TITLE_FIELD = (AppiumBy.ID, "com.google.android.keep:id/editable_title")
    CONTENT_FIELD = (AppiumBy.ID, "com.google.android.keep:id/edit_note_text")
    BACK_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Navigate up")
    MORE_OPTIONS_BUTTON = (AppiumBy.ID, "com.google.android.keep:id/editor_action_button")
    REMINDER_BUTTON = (AppiumBy.ID, "com.google.android.keep:id/toolbar_reminder_button")
    REMINDER_DATE_TIME = (AppiumBy.ID, "com.google.android.keep:id/reminder_chip_text")
    COLLABORATORS_MENU_ITEM = (AppiumBy.XPATH, "//android.widget.TextView[@text='Collaborators']")
    DELETE_MENU_ITEM = (AppiumBy.XPATH, "//android.widget.TextView[@text='Delete']")

    # Reminder dialog locators
    PICK_DATE_TIME = (AppiumBy.XPATH, "//android.widget.TextView[@text='Pick a date & time']")
    DATE_PICKER = (AppiumBy.CLASS_NAME, "android.widget.DatePicker")
    TIME_PICKER = (AppiumBy.CLASS_NAME, "android.widget.TimePicker")
    SAVE_REMINDER_BUTTON = (AppiumBy.ID, "com.google.android.keep:id/save_reminder")
    REPEAT_OPTION = (AppiumBy.ID, "com.google.android.keep:id/menu_switch_to_recurrence")

    # Collaborators dialog locators
    COLLABORATOR_EMAIL_FIELD = (AppiumBy.ID, "com.google.android.keep:id/email")
    SAVE_COLLABORATOR_BUTTON = (AppiumBy.ID, "com.google.android.keep:id/save")

    def __init__(self, driver):
        """
        Initialize Note Page

        Args:
            driver: Appium WebDriver instance
        """
        super().__init__(driver)

    def enter_title(self, title):
        """
        Enter title for the note

        Args:
            title: Title text
        """
        self.send_keys(self.TITLE_FIELD, title)

    def enter_content(self, content):
        """
        Enter content for the note

        Args:
            content: Note content text
        """
        self.send_keys(self.CONTENT_FIELD, content)

    def click_back_button(self):
        """Click the back button to save and exit"""
        self.click(self.BACK_BUTTON)

    def click_more_options(self):
        """Click the more options menu (three dots)"""
        self.click(self.MORE_OPTIONS_BUTTON)

    def click_reminder_button(self):
        """Click the reminder button"""
        self.click(self.REMINDER_BUTTON)

    def get_reminder_text(self):
        """
        Get the reminder date/time text

        Returns:
            str: Reminder date/time text
        """
        return self.get_text(self.REMINDER_DATE_TIME)

    def is_reminder_displayed(self):
        """
        Check if reminder is displayed on the note

        Returns:
            bool: True if reminder is displayed, False otherwise
        """
        return self.is_displayed(self.REMINDER_DATE_TIME)

    def click_reminder_to_edit(self):
        """Click on the reminder chip to edit it"""
        self.click(self.REMINDER_DATE_TIME)

    def select_pick_date_time(self):
        """Select 'Pick a date & time' option in reminder dialog"""
        self.click(self.PICK_DATE_TIME)

    def save_reminder(self):
        """Click save button in reminder dialog"""
        self.click(self.SAVE_REMINDER_BUTTON)

    def click_repeat_option(self):
        """Click the repeat option in reminder dialog"""
        self.click(self.REPEAT_OPTION)

    def click_collaborators_menu(self):
        """
        Click 'Collaborators' in the more options menu
        Note: More options menu must be opened first
        """
        self.click(self.COLLABORATORS_MENU_ITEM)

    def enter_collaborator_email(self, email):
        """
        Enter collaborator email address

        Args:
            email: Email address of the collaborator
        """
        self.send_keys(self.COLLABORATOR_EMAIL_FIELD, email)

    def save_collaborator(self):
        """Click save button to add collaborator"""
        self.click(self.SAVE_COLLABORATOR_BUTTON)

    def click_delete_menu(self):
        """
        Click 'Delete' in the more options menu
        Note: More options menu must be opened first
        """
        self.click(self.DELETE_MENU_ITEM)

    def create_note(self, title=None, content=None):
        """
        Create a note with title and/or content

        Args:
            title: Optional title text
            content: Optional content text
        """
        if title:
            self.enter_title(title)
        if content:
            self.enter_content(content)
        self.click_back_button()

    def get_title(self):
        """
        Get the current title text

        Returns:
            str: Title text
        """
        return self.get_text(self.TITLE_FIELD)

    def get_content(self):
        """
        Get the current content text

        Returns:
            str: Content text
        """
        return self.get_text(self.CONTENT_FIELD)
