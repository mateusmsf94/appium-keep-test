"""
Test cases for Delete Note functionality

FUNCIONALIDADE: Excluir uma nota
ESTÓRIA DE USUÁRIO: Eu, como usuário do aplicativo Google Keep,
preciso excluir uma nota existente para remover informações
que não são mais necessárias.
"""
import pytest
from pages import HomePage, NotePage, SearchPage


class TestDeleteNote:
    """Test cases for deleting notes in Google Keep"""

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
        self.note_page = NotePage(driver)
        self.search_page = SearchPage(driver)

        # Ensure we're on home screen
        time.sleep(2)
        for _ in range(5):
            try:
                driver.find_element(AppiumBy.ID, "com.google.android.keep:id/speed_dial_create_close_button")
                try:
                    driver.find_element(AppiumBy.ID, "com.google.android.keep:id/notes")
                    break
                except:
                    driver.back()
                    time.sleep(0.5)
            except:
                driver.back()
                time.sleep(0.5)

    @pytest.fixture
    def create_note_for_deletion(self):
        """
        Fixture to create a note before deletion tests

        Returns:
            dict: Dictionary with note title and content
        """
        note_data = {
            'title': 'Note to Delete',
            'content': 'This note will be deleted'
        }

        # Create a note
        self.home_page.click_create_note_button()
        self.note_page.enter_title(note_data['title'])
        self.note_page.enter_content(note_data['content'])
        self.note_page.click_back_button()

        return note_data

    def test_delete_existing_note(self, create_note_for_deletion):
        """
        CENÁRIO 1: Validar exclusão de nota existente

        Pré-condição: Usuário na tela inicial com nota criada

        Passos:
        1 - Selecionar uma nota existente
        2 - Clicar no menu de opções
        3 - Clicar em "Excluir"

        Resultado esperado: A nota é removida da tela inicial
        """
        import time
        note_data = create_note_for_deletion

        # Step 1: Verify note exists on home screen
        time.sleep(1)
        assert self.home_page.is_note_displayed(note_data['title']), \
            "Note should be displayed before deletion"

        # Step 2: Open the note
        self.home_page.click_note_by_title(note_data['title'])
        time.sleep(1)

        # Step 3: Click more options menu
        self.note_page.click_more_options()
        time.sleep(1)

        # Step 4: Click Delete option
        self.note_page.click_delete_menu()
        time.sleep(2)

        # Verification: Note should no longer be on home screen
        assert not self.home_page.is_note_displayed(note_data['title']), \
            "Note should not be displayed after deletion"

    def test_verify_deleted_note_not_in_search(self, create_note_for_deletion):
        """
        CENÁRIO 2: Validar que nota excluída não aparece na pesquisa

        Pré-condição: Usuário na tela inicial com nota criada

        Passos:
        1 - Excluir a nota
        2 - Pesquisar pelo título da nota excluída

        Resultado esperado: A nota não é encontrada na pesquisa
        """
        import time
        note_data = create_note_for_deletion

        # Step 1: Delete the note
        time.sleep(1)
        self.home_page.click_note_by_title(note_data['title'])
        time.sleep(1)
        self.note_page.click_more_options()
        time.sleep(1)
        self.note_page.click_delete_menu()
        time.sleep(2)

        # Step 2: Search for the deleted note
        self.home_page.click_search_bar()
        time.sleep(1)
        self.search_page.enter_search_query(note_data['title'])
        time.sleep(2)

        # Verification: Note should not appear in search results
        assert not self.search_page.is_result_displayed(note_data['title']), \
            "Deleted note should not appear in search results"
