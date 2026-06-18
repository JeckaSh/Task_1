import pytest

from praktikum.bun import Bun

class TestBun:
    
    def test_bun_init(self, bun):
        assert bun.name == 'Классическая'
        assert bun.price == 10.0

    def test_bun_get_name(self, bun):
        assert bun.get_name() == 'Классическая'

    def test_bun_get_price(self, bun):
        assert bun.get_price() == 10.0