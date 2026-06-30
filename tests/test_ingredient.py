import pytest

from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import *
from constants.data import IngredientsConstants

class TestIngredient:
    
    @pytest.mark.parametrize('type, name, price', [(INGREDIENT_TYPE_SAUCE, IngredientsConstants.SOE_SAUCE, 10.0), (INGREDIENT_TYPE_FILLING, IngredientsConstants.CLASSIC_CUTLET, 30.0)])
    def test_ingredient_init_type(self, type, name, price):
        ingredient = Ingredient(type, name, price)
        assert ingredient.type == type

    @pytest.mark.parametrize('type, name, price', [(INGREDIENT_TYPE_SAUCE, IngredientsConstants.SOE_SAUCE, 10.0), (INGREDIENT_TYPE_FILLING, IngredientsConstants.CLASSIC_CUTLET, 30.0)])
    def test_ingredient_init_name(self, type, name, price):
        ingredient = Ingredient(type, name, price)
        assert ingredient.name == name

    @pytest.mark.parametrize('type, name, price', [(INGREDIENT_TYPE_SAUCE, IngredientsConstants.SOE_SAUCE, 10.0), (INGREDIENT_TYPE_FILLING, IngredientsConstants.CLASSIC_CUTLET, 30.0)])
    def test_ingredient_init_price(self, type, name, price):
        ingredient = Ingredient(type, name, price)
        assert ingredient.price == price

    @pytest.mark.parametrize('type', [(INGREDIENT_TYPE_SAUCE), (INGREDIENT_TYPE_FILLING)])
    def test_ingredient_get_type(self, type):
        ingredient = Ingredient(type, IngredientsConstants.INGREDIENT, 9.99)
        assert ingredient.get_type() == type

    def test_ingredient_get_name(self, ingredient_filling):
        assert ingredient_filling.get_name() == IngredientsConstants.CLASSIC_CUTLET

    def test_ingredient_get_price(self, ingredient_sauce):
        assert ingredient_sauce.get_price() == 10.0
        