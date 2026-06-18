import pytest

from praktikum.ingredient_types import *

class TestDatabse:

    def test_database_total_buns_count(self, database):
        assert len(database.available_buns()) == 3

    def test_database_total_ingredients_count(self, database):
        assert len(database.available_ingredients()) == 6

    @pytest.mark.parametrize('index, name, price', [(0, "black bun", 100), (1, "white bun", 200), (2, "red bun", 300)])
    def test_database_buns_init(self, database, index, name, price):
        buns = database.available_buns()

        assert buns[index].get_name() == name
        assert buns[index].get_price() == price

    @pytest.mark.parametrize('index, type, name, price', [
        (0, INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (1, INGREDIENT_TYPE_SAUCE, "sour cream", 200),
        (2, INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
        (3, INGREDIENT_TYPE_FILLING, "cutlet", 100),
        (4, INGREDIENT_TYPE_FILLING, "dinosaur", 200),
        (5, INGREDIENT_TYPE_FILLING, "sausage", 300)
    ])
    def test_database_ingredients_init(self, database, index, type, name, price):
        ingredients = database.available_ingredients()

        assert ingredients[index].get_type() == type
        assert ingredients[index].get_name() == name
        assert ingredients[index].get_price() == price
