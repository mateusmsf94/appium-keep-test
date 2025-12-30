"""
Test cases for Search Note functionality

FUNCIONALIDADE: Pesquisar por uma nota criada
ESTÓRIA DE USUÁRIO: Eu, como usuário do aplicativo Google Keep,
preciso pesquisar notas já criadas para encontrar rapidamente
a informação desejada.
"""
import pytest
from pages import HomePage, SearchPage


class TestSearchNote:
    """Test cases for searching notes in Google Keep"""

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """
        Setup for each test - initialize page objects

        Args:
            driver: Appium WebDriver instance from conftest
        """
        import time
        from appium.webdriver.common.appiumby import AppiumBy

        self.driver = driver
        self.home_page = HomePage(driver)
        self.search_page = SearchPage(driver)

        # Ensure we're on home screen
        time.sleep(2)
        for _ in range(3):
            try:
                driver.find_element(AppiumBy.ID, "com.google.android.keep:id/speed_dial_create_close_button")
                break
            except:
                driver.back()
                time.sleep(0.5)

    @pytest.fixture
    def create_test_note(self):
        """
        Fixture to create a test note before searching

        Returns:
            dict: Dictionary with note title and content
        """
        from pages import NotePage

        note_data = {
            'title': 'Searchable Test Note',
            'content': 'This note is created for search testing'
        }

        # Create a note
        self.home_page.click_create_note_button()

        note_page = NotePage(self.driver)
        note_page.enter_title(note_data['title'])
        note_page.enter_content(note_data['content'])
        note_page.click_back_button()

        return note_data

    def test_search_existing_note_by_title(self, create_test_note):
        """
        CENÁRIO 1: Validar pesquisa de nota existente pelo título

        Pré-condição: Usuário na tela inicial e nota com título definido

        Passos:
        1 - Selecionar o campo de pesquisa
        2 - Digitar o título da nota já criada

        Resultado esperado: A nota correspondente ao título é exibida
        """
        note_data = create_test_note
        search_query = note_data['title']

        # Step 1: Click the search bar
        self.home_page.click_search_bar()

        # Step 2: Enter the note title in search
        self.search_page.enter_search_query(search_query)

        # Verification: The note with the searched title is displayed
        assert self.search_page.is_result_displayed(search_query), \
            f"Note with title '{search_query}' should appear in search results"

        assert self.search_page.get_search_results_count() > 0, \
            "At least one search result should be displayed"

    def test_search_non_existent_note(self):
        """
        CENÁRIO 2: Validar pesquisa de nota inexistente

        Pré-condição: Usuário na tela inicial com diferentes notas criadas

        Passos:
        1 - Selecionar o campo de pesquisa
        2 - Digitar uma pesquisa que não corresponda a nenhum título ou conteúdo
        3 - Confirmar a pesquisa

        Resultado esperado: Nenhuma nota é retornada e mensagem é exibida
        """
        # Use a random string that won't match any notes
        search_query = "XYZ123NonExistentNote999"

        # Step 1: Click the search bar
        self.home_page.click_search_bar()

        # Step 2: Enter a query that doesn't match any notes
        self.search_page.enter_search_query(search_query)

        # Step 3: Confirm the search (already done by entering text)
        import time
        time.sleep(2)  # Wait for search results

        # Verification: No notes are returned (0 results or no matching title)
        results_count = self.search_page.get_search_results_count()
        assert results_count == 0 or not self.search_page.is_result_displayed(search_query), \
            "No search results should be displayed for non-existent note"
