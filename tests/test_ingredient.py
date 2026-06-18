import pytest

from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import *

class TestIngredient:
    
    @pytest.mark.parametrize('type, name, price', [(INGREDIENT_TYPE_SAUCE, 'Соевый соус', 10.0), (INGREDIENT_TYPE_FILLING, 'Котлета', 30.0)])
    def test_ingredient_init(self, type, name, price):
        ingredient = Ingredient(type, name, price)
        assert ingredient.type == type
        assert ingredient.name == name
        assert ingredient.price == price

    @pytest.mark.parametrize('type', [(INGREDIENT_TYPE_SAUCE), (INGREDIENT_TYPE_FILLING)])
    def test_ingredient_get_type(self, type):
        ingredient = Ingredient(type, 'Ингредиент', 9.99)
        assert ingredient.get_type() == type

    def test_ingredient_get_name(self, ingredient_filling):
        assert ingredient_filling.get_name() == 'Котлета'

    def test_ingredient_get_price(self, ingredient_sauce):
        assert ingredient_sauce.get_price() == 10.0
        