import pytest
from board import HIT, MISS, SUNK, Board
from coordinate import Coordinate
from errors import PlacementError, InvalidShotError
from ship import standard_fleet


def test_place_ship_places_horizontal_ship() -> None:
    board = Board(10)
    ship = standard_fleet()[1]
    board.place_ship(ship, Coordinate(2, 4), True)
    assert board.board[Coordinate(2, 4)] == ship
    assert board.board[Coordinate(2, 5)] == ship
    assert board.board[Coordinate(2, 6)] == ship
    assert board.board[Coordinate(2, 7)] == ship


def test_place_ship_places_vertical_ship() -> None:
    board = Board(10)
    ship = standard_fleet()[1]
    board.place_ship(ship, Coordinate(2, 4), False)
    assert board.board[Coordinate(2, 4)] == ship
    assert board.board[Coordinate(3, 4)] == ship
    assert board.board[Coordinate(4, 4)] == ship
    assert board.board[Coordinate(5, 4)] == ship


def test_place_ship_at_edge_succesfully_vertical() -> None:
    board = Board(10)
    ship = standard_fleet()[1]
    board.place_ship(ship, Coordinate(6, 9), False)
    assert board.board[Coordinate(6, 9)] == ship
    assert board.board[Coordinate(7, 9)] == ship
    assert board.board[Coordinate(8, 9)] == ship
    assert board.board[Coordinate(9, 9)] == ship


def test_place_ship_at_edge_succesfully_horizontal() -> None:
    board = Board(10)
    ship = standard_fleet()[1]
    board.place_ship(ship, Coordinate(9, 6), True)
    assert board.board[Coordinate(9, 6)] == ship
    assert board.board[Coordinate(9, 7)] == ship
    assert board.board[Coordinate(9, 8)] == ship
    assert board.board[Coordinate(9, 9)] == ship


def test_place_ship_overlap_refused_and_first_ship_exists() -> None:
    board = Board(10)
    fleet = standard_fleet()
    ship1 = fleet[1]
    ship2 = fleet[2]

    board.place_ship(ship1, Coordinate(3, 4), True)
    with pytest.raises(PlacementError):
        board.place_ship(ship2, Coordinate(2, 5), False)
    assert board.board[Coordinate(3, 4)] == ship1
    assert board.board[Coordinate(3, 5)] == ship1
    assert board.board[Coordinate(3, 6)] == ship1
    assert board.board[Coordinate(3, 7)] == ship1


def test_place_ship_one_square_past_edge_horizontal_is_refused() -> None:
    board = Board(10)
    fleet = standard_fleet()
    ship1 = fleet[1]
    with pytest.raises(PlacementError):
        board.place_ship(ship1, Coordinate(3, 7), True)


def test_place_ship_one_square_past_edge_vertical_is_refused() -> None:
    board = Board(10)
    fleet = standard_fleet()
    ship1 = fleet[1]
    with pytest.raises(PlacementError):
        board.place_ship(ship1, Coordinate(7, 4), False)


def test_receive_shot_empty_square_returns_miss() -> None:
    board = Board(10)
    fleet = standard_fleet()
    ship1 = fleet[1]
    board.place_ship(ship1, Coordinate(2, 4), True)
    assert board.receive_shot(Coordinate(1, 4)) == MISS


def test_receive_shot_ship_square_returns_hit() -> None:
    board = Board(10)
    fleet = standard_fleet()
    ship1 = fleet[1]
    board.place_ship(ship1, Coordinate(2, 4), True)
    assert board.receive_shot(Coordinate(2, 4)) == HIT


def test_receive_shot_ship_last_square_hit_returns_sunk() -> None:
    board = Board(10)
    fleet = standard_fleet()
    ship1 = fleet[4]
    board.place_ship(ship1, Coordinate(2, 4), True)
    assert board.receive_shot(Coordinate(2, 4)) == HIT
    assert board.receive_shot(Coordinate(2, 5)) == SUNK


def test_receive_shot_raise_invalid_shot_error_when_off_the_board() -> None:
    board = Board(10)
    with pytest.raises(InvalidShotError):
        board.receive_shot(Coordinate(2, 10))


def test_receive_shot_hit_already_hit_ship_square_raises_invalid_shot_error() -> None:
    board = Board(10)
    fleet = standard_fleet()
    ship1 = fleet[4]
    board.place_ship(ship1, Coordinate(2, 4), True)
    board.receive_shot(Coordinate(2, 4))
    with pytest.raises(InvalidShotError):
        board.receive_shot(Coordinate(2, 4))


def test_receive_shot_hit_already_once_hit_ship_square_keeps_times_hit_one() -> None:
    board = Board(10)
    fleet = standard_fleet()
    ship1 = fleet[4]
    board.place_ship(ship1, Coordinate(2, 4), True)
    board.receive_shot(Coordinate(2, 4))
    with pytest.raises(InvalidShotError):
        board.receive_shot(Coordinate(2, 4))
    assert ship1.times_hit == 1


def test_receive_shot_hit_empty_square_twice_raises_invalid_shot_error() -> None:
    board = Board(10)
    board.receive_shot(Coordinate(5, 5))
    with pytest.raises(InvalidShotError):
        board.receive_shot(Coordinate(5, 5))


def test_all_sunk_check() -> None:
    board = Board(10)
    fleet = standard_fleet()
    ship = fleet[1]
    board.place_ship(ship, Coordinate(2, 4), True)
    assert board.all_sunk is False


def test_all_sunk_check_with_no_ships_should_return_false() -> None:
    board = Board(10)
    assert board.all_sunk is False


def test_all_sunk_should_return_true_when_all_ships_are_sunk() -> None:
    board = Board(10)
    fleet = standard_fleet()
    ship1 = fleet[1]
    board.place_ship(ship1, Coordinate(2, 4), True)
    ship2 = fleet[3]
    board.place_ship(ship2, Coordinate(4, 6), True)
    ship2 = fleet[4]
    board.place_ship(ship2, Coordinate(7, 7), False)

    board.receive_shot(Coordinate(2, 4))
    board.receive_shot(Coordinate(2, 5))
    board.receive_shot(Coordinate(2, 6))
    board.receive_shot(Coordinate(2, 7))
    board.receive_shot(Coordinate(4, 6))
    board.receive_shot(Coordinate(4, 7))
    board.receive_shot(Coordinate(4, 8))
    board.receive_shot(Coordinate(7, 7))
    board.receive_shot(Coordinate(8, 7))

    assert board.all_sunk is True
