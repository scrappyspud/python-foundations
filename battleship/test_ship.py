from ship import Ship
import pytest


def test_ship_when_length_less_than_1() -> None:
    with pytest.raises(ValueError):
        Ship("SS Stampy", 0)
