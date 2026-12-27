import pytest
from ship import Ship


def test_ship_when_length_less_than_1() -> None:
    with pytest.raises(ValueError):
        Ship("SS Stampy", 0)


def test_ship_hit_records_one_hit() -> None:
    ship = Ship("SS Stampy", 4)
    ship.hit()
    assert ship.times_hit == 1


def test_ship_has_sunk_when_times_hit_equal_length_of_ship() -> None:
    ship_length = 4
    ship = Ship("SS Stampy", ship_length)
    for _ in range(ship_length):
        ship.hit()
    assert ship.is_sunk == True
