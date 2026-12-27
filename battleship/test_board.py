from board import Board
from coordinate import Coordinate
from ship import standard_fleet

fleet = standard_fleet


def test_place_ship_places_horizontal_ship():
    board = Board(10)
    ship = standard_fleet()[1]
    board.place_ship(ship, Coordinate(2, 4), True)
    assert board.board[Coordinate(2, 4)] == ship
    assert board.board[Coordinate(2, 5)] == ship
    assert board.board[Coordinate(2, 6)] == ship
    assert board.board[Coordinate(2, 7)] == ship


def test_place_ship_places_vertical_ship():
    board = Board(10)
    ship = standard_fleet()[1]
    board.place_ship(ship, Coordinate(2, 4), False)
    assert board.board[Coordinate(2, 4)] == ship
    assert board.board[Coordinate(3, 4)] == ship
    assert board.board[Coordinate(4, 4)] == ship
    assert board.board[Coordinate(5, 4)] == ship
