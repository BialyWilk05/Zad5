import pytest
from src.manager import Manager

def test_apartment_costs(manager):
    assert manager.get_apartment_costs('A1', 2024, 3) == 450.0
    assert manager.get_apartment_costs('B99', 2024, 3) is None
    assert manager.get_apartment_costs('A1', 1990, 1) == 0.0