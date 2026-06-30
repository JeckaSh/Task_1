import pytest

from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.database import Database
from praktikum.burger import Burger
from praktikum.ingredient_types import *

from constants.data import IngredientsConstants

@pytest.fixture
def bun():
    bun = Bun(IngredientsConstants.CLASSIC_BUN, 10.0)
    return bun

@pytest.fixture
def ingredient_sauce():
    ingredient_sauce = Ingredient(INGREDIENT_TYPE_SAUCE, IngredientsConstants.SOE_SAUCE, 10.0)
    return ingredient_sauce

@pytest.fixture
def ingredient_filling():
    ingredient_filling = Ingredient(INGREDIENT_TYPE_FILLING, IngredientsConstants.CLASSIC_CUTLET, 30.0)
    return ingredient_filling

@pytest.fixture
def database():
    db = Database()
    return db

@pytest.fixture
def burger():
    burger = Burger()
    return burger