from constants.data import IngredientsConstants

class TestBun:
    
    def test_bun_init_name(self, bun):
        assert bun.name == IngredientsConstants.CLASSIC_BUN

    def test_bun_init_price(self, bun):
        assert bun.price == 10.0

    def test_bun_get_name(self, bun):
        assert bun.get_name() == IngredientsConstants.CLASSIC_BUN

    def test_bun_get_price(self, bun):
        assert bun.get_price() == 10.0