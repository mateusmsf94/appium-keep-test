"""
Home Page - Main screen of Google Keep
"""
from appium.webdriver.common.appiumby import AppiumBy
from utils import BasePage


class HomePage(BasePage):
    """Page object for Google Keep home screen"""

    # Locators
    FAB_BUTTON = (AppiumBy.ID, "com.google.android.keep:id/speed_dial_create_close_button")
    NEW_TEXT_NOTE_BUTTON = (AppiumBy.ID, "com.google.android.keep:id/new_note_button")
    NEW_LIST_BUTTON = (AppiumBy.ID, "com.google.android.keep:id/new_list_button")
    SEARCH_BAR = (AppiumBy.ID, "com.google.android.keep:id/toolbar")
    NOTE_ITEM = (AppiumBy.ID, "com.google.android.keep:id/browse_note_interior_content")
    NOTE_TITLE = (AppiumBy.ID, "com.google.android.keep:id/index_note_title")
    NOTE_TEXT = (AppiumBy.ID, "com.google.android.keep:id/index_note_text_description")
    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Open navigation drawer")

    def __init__(self, driver):
        """
        Initialize Home Page

        Args:
            driver: Appium WebDriver instance
        """
        super().__init__(driver)

    def click_create_note_button(self):
        """Click the FAB and then the 'New text note' button"""
        import time

        # Check if speed dial menu is already open
        try:
            self.driver.find_element(*self.NEW_TEXT_NOTE_BUTTON)
            # Menu is already open - click the new note button directly
            self.click(self.NEW_TEXT_NOTE_BUTTON)
            return
        except:
            pass

        # Menu is not open - click FAB to open speed dial menu
        self.click(self.FAB_BUTTON)
        # Wait for menu animation
        time.sleep(2)

        # Check if menu opened, if not try again
        try:
            self.driver.find_element(*self.NEW_TEXT_NOTE_BUTTON)
        except:
            # Try clicking FAB again
            self.click(self.FAB_BUTTON)
            time.sleep(2)

        # Click the "New text note" option
        self.click(self.NEW_TEXT_NOTE_BUTTON)

    def click_search_bar(self):
        """Click the search bar"""
        self.click(self.SEARCH_BAR)

    def get_all_notes(self):
        """
        Get all notes displayed on the home screen

        Returns:
            list: List of note elements
        """
        return self.find_elements(self.NOTE_ITEM)

    def find_note_by_title(self, title):
        """
        Find a note by its title

        Args:
            title: Title of the note to find

        Returns:
            WebElement: Note element if found, None otherwise
        """
        notes = self.find_elements(self.NOTE_TITLE)
        for note in notes:
            if title in note.text:
                return note
        return None

    def click_note_by_title(self, title):
        """
        Click a note by its title

        Args:
            title: Title of the note to click
        """
        note = self.find_note_by_title(title)
        if note:
            note.click()
        else:
            raise Exception(f"Note with title '{title}' not found")

    def is_note_displayed(self, title):
        """
        Check if a note with the given title is displayed

        Args:
            title: Title of the note

        Returns:
            bool: True if note is displayed, False otherwise
        """
        return self.find_note_by_title(title) is not None

    def get_notes_count(self):
        """
        Get the count of notes displayed

        Returns:
            int: Number of notes
        """
        return len(self.get_all_notes())
