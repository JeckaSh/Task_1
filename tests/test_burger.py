import pytest
from unittest.mock import Mock

from praktikum.burger import Burger
from constants.data import IngredientsConstants

class TestBurger:
    
    def test_burger_init_without_bun(self):
        burger = Burger()
        assert burger.bun == None

    def test_burger_init_without_ingredients(self):
        burger = Burger()
        assert burger.ingredients == []

    @pytest.mark.parametrize('name', [(IngredientsConstants.BLACK_BUN), (IngredientsConstants.WHITE_BUN), (IngredientsConstants.RED_BUN)])
    def test_burger_set_bun(self, burger, name):
        bun = Mock()
        bun.get_name.return_value = name

        db = Mock()
        db.available_buns.return_value = [bun]

        burger.set_buns(db.available_buns()[0])

        assert burger.bun.get_name() == name
    
    @pytest.mark.parametrize('name', [(IngredientsConstants.CLASSIC_CUTLET), (IngredientsConstants.DINO), (IngredientsConstants.SAUSAGE)])
    def test_burger_add_ingredients(self, burger, name):
        ingredient = Mock()
        ingredient.get_name.return_value = name

        db = Mock()
        db.available_ingredients.return_value = [ingredient]

        ingredients = db.available_ingredients()

        burger.add_ingredient(ingredients[0])

        assert burger.ingredients[0].get_name() == name
    
    def test_burger_remove_ingredient(self, burger):
        ing1 = Mock()
        ing2 = Mock()

        db = Mock()
        db.available_ingredients.return_value = [ing1, ing2]

        ingredients = db.available_ingredients()

        burger.add_ingredient(ingredients[0])
        burger.add_ingredient(ingredients[1])

        max_len = len(burger.ingredients)

        burger.remove_ingredient(1)

        current_len = len(burger.ingredients)

        assert current_len < max_len

    def test_burger_move_ingredients(self, burger, ingredient_sauce, ingredient_filling):
        burger.add_ingredient(ingredient_sauce)
        burger.add_ingredient(ingredient_filling)

        burger.move_ingredient(1, 0)

        expected_result = [ingredient_filling, ingredient_sauce]

        assert burger.ingredients == expected_result
    
    @pytest.mark.parametrize('bun_price, ing1_price, ing2_price, expected_price', [
        (50, 20, 30, 150),
        (100, 25, 50, 275),
        (175, 50, 100, 500)
    ])
    def test_burger_get_price(self, burger, bun_price, ing1_price, ing2_price, expected_price):
        bun = Mock()
        bun.get_price.return_value = bun_price

        ing1 = Mock()
        ing1.get_price.return_value = ing1_price

        ing2 = Mock()
        ing2.get_price.return_value = ing2_price

        db = Mock()
        db.available_buns.return_value = [bun]
        db.available_ingredients.return_value = [ing1, ing2]
        buns = db.available_buns()
        ingredients = db.available_ingredients()

        burger.set_buns(buns[0])
        burger.add_ingredient(ingredients[0])
        burger.add_ingredient(ingredients[1])

        assert burger.get_price() == expected_price
    
    def test_burger_get_receipt(self, burger):
        bun = Mock()
        bun.get_name.return_value = 'black bun'
        bun.get_price.return_value = 50

        ing1 = Mock()
        ing1.get_name.return_value = 'hot sauce'
        ing1.get_price.return_value = 30
        ing1.get_type.return_value = 'sauce'

        ing2 = Mock()
        ing2.get_name.return_value = 'cutlet'
        ing2.get_price.return_value = 80
        ing2.get_type.return_value = 'filling'

        db = Mock()
        db.available_buns.return_value = [bun]
        db.available_ingredients.return_value = [ing1, ing2]
        buns = db.available_buns()
        ingredients = db.available_ingredients()

        burger.set_buns(buns[0])
        burger.add_ingredient(ingredients[0])
        burger.add_ingredient(ingredients[1])

        receipt = burger.get_receipt()
        lines = receipt.splitlines()

        assert lines[0] == "(==== black bun ====)"
        assert lines[1] == "= sauce hot sauce ="
        assert lines[2] == "= filling cutlet ="
        assert lines[3] == "(==== black bun ====)"
        assert lines[4] == ''
        assert lines[5] == "Price: 210"
