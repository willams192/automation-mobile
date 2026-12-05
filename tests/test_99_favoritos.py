import pytest
from pages.foodPage import FoodPage

@pytest.fixture
def food_page(driver):
    driver.activate_app("com.taxis99")
    page = FoodPage(driver)
    page.open_food_page()
    page.clear_favorites()
    yield page
    driver.terminate_app("com.taxis99")

def test_favoritar_restaurante(food_page):
    
    food_page.open_food_page()
    food_page.open_restaurant()

    food_page.click_favor_unselected()

    assert food_page.check_favor_selected() == food_page.get_favor_selected(), \
        "O botão não foi alterado para selecionado."

    

def test_desfavoritar_restaurante(food_page):
    food_page.open_food_page()
    food_page.open_restaurant()
    food_page.click_favor_unselected()    

    food_page.return_back()
    food_page.open_restaurant()
    food_page.click_favor_selected()

    assert food_page.check_favor_selected() == food_page.get_favor_unselected(), \
        "O botão de favoritar não foi desmarcado corretamente."