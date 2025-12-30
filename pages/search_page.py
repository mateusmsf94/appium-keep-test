"""
Search Page - Search functionality screen
"""
from appium.webdriver.common.appiumby import AppiumBy
from utils import BasePage


class SearchPage(BasePage):
    """Page object for Search screen"""

    # Locators
    SEARCH_INPUT = (AppiumBy.ID, "com.google.android.keep:id/search_actionbar_query_text")
    SEARCH_BACK_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Collapse")
    SEARCH_RESULT_ITEM = (AppiumBy.ID, "com.google.android.keep:id/browse_note_interior_content")
    SEARCH_RESULT_TITLE = (AppiumBy.ID, "com.google.android.keep:id/index_note_title")
    NO_RESULTS_MESSAGE = (AppiumBy.ID, "com.google.android.keep:id/empty_state_text")

    def __init__(self, driver):
        """
        Initialize Search Page

        Args:
            driver: Appium WebDriver instance
        """
        super().__init__(driver)

    def enter_search_query(self, query):
        """
        Enter search query

        Args:
            query: Search text
        """
        self.send_keys(self.SEARCH_INPUT, query)

    def get_search_results(self):
        """
        Get all search results

        Returns:
            list: List of search result elements
        """
        return self.find_elements(self.SEARCH_RESULT_ITEM)

    def get_search_results_count(self):
        """
        Get count of search results

        Returns:
            int: Number of search results
        """
        return len(self.get_search_results())

    def is_no_results_message_displayed(self):
        """
        Check if 'no results' message is displayed

        Returns:
            bool: True if no results message is shown, False otherwise
        """
        return self.is_displayed(self.NO_RESULTS_MESSAGE, timeout=5)

    def find_result_by_title(self, title):
        """
        Find a search result by title

        Args:
            title: Title to search for

        Returns:
            WebElement: Result element if found, None otherwise
        """
        results = self.find_elements(self.SEARCH_RESULT_TITLE)
        for result in results:
            if title in result.text:
                return result
        return None

    def is_result_displayed(self, title):
        """
        Check if a result with the given title is displayed

        Args:
            title: Title to check

        Returns:
            bool: True if result is displayed, False otherwise
        """
        return self.find_result_by_title(title) is not None

    def click_back_button(self):
        """Click back button to exit search"""
        self.click(self.SEARCH_BACK_BUTTON)

    def click_search_result(self, title):
        """
        Click a search result by title

        Args:
            title: Title of the result to click
        """
        result = self.find_result_by_title(title)
        if result:
            result.click()
        else:
            raise Exception(f"Search result with title '{title}' not found")
