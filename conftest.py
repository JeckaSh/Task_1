import pytest

from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.database import Database
from praktikum.burger import Burger
from praktikum.ingredient_types import *

@pytest.fixture
def bun():
    bun = Bun('Классическая', 10.0)
    return bun

@pytest.fixture
def ingredient_sauce():
    ingredient_sauce = Ingredient(INGREDIENT_TYPE_SAUCE, 'Соевый соус', 10.0)
    return ingredient_sauce

@pytest.fixture
def ingredient_filling():
    ingredient_filling = Ingredient(INGREDIENT_TYPE_FILLING, 'Котлета', 30.0)
    return ingredient_filling

@pytest.fixture
def database():
    db = Database()
    return db

@pytest.fixture
def burger():
    burger = Burger()
    return burger