from coordinate import Coordinate
from errors import InvalidShotError, PlacementError
from ship import Ship


class Board:
    def __init__(self, size: int = 10) -> None:
        self.board = {
            Coordinate(row + 1, col + 1): None
            for row in range(size)
            for col in range(size)
        }

        self.size = size

    def place_ship(self, ship: Ship, start: Coordinate, horizontal: bool) -> None:
        if start in self.board:
            if horizontal and ship.length + start.col <= self.size:
                for i in range(start.col, ship.length + start.col):
                    if self.board[Coordinate(start.row, i)] != None:
                        raise PlacementError("Ship already exists here.")
                for i in range(start.col, ship.length + start.col):
                    self.board[Coordinate(start.row, i)] = ship
            elif not horizontal and ship.length + start.row <= self.size:
                for i in range(start.row, ship.length + start.row):
                    if self.board[Coordinate(i, start.col)] != None:
                        raise PlacementError("Ship already exists here.")
                for i in range(start.row, ship.length + start.row):
                    self.board[Coordinate(i, start.col)] = ship
            else:
                raise PlacementError("Out of bounds.")
        else:
            raise PlacementError("Out of bounds.")
