import pytest
from pages.corridaPage import CorridaPage

@pytest.fixture
def corrida_page(driver):
    driver.activate_app("com.taxis99")
    yield CorridaPage(driver)
    driver.terminate_app("com.taxis99")
    
def test_selecionar_destino_corrida(corrida_page):
    corrida_page.open_corrida_page()
    corrida_page.selecionar_destino()
    
    corrida_page.inserir_destino("Shopping")
    assert corrida_page.get_destino() == "Shopping", \
        "O destino inserido não corresponde ao esperado."
    
    corrida_page.confirmar_destino()
    assert corrida_page.get_btn_solicitar_pop().is_displayed(), \
        "O destino não foi selecionado corretamente."
        
        
def test_destino_inexistente(corrida_page):
    corrida_page.open_corrida_page()
    corrida_page.selecionar_destino()

    corrida_page.inserir_destino("^!@&#;@:")

    assert corrida_page.get_destino_not_found().text == \
        "Nenhum resultado encontrado. Tente outro endereço."        