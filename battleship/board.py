from coordinate import Coordinate
from errors import InvalidShotError, PlacementError
from ship import Ship

MISS = "miss"
HIT = "hit"
SUNK = "sunk"


class Board:
    def __init__(self, size: int = 10) -> None:
        self.board: dict[Coordinate, Ship | None] = {
            Coordinate(row, col): None for row in range(size) for col in range(size)
        }
        self.shots_taken: set[Coordinate] = set()
        self.size = size

    def place_ship(self, ship: Ship, start: Coordinate, horizontal: bool) -> None:
        if start in self.board:
            if horizontal and ship.length + start.col <= self.size:
                for i in range(start.col, ship.length + start.col):
                    if self.board[Coordinate(start.row, i)] is not None:
                        raise PlacementError("Ship already exists here.")
                for i in range(start.col, ship.length + start.col):
                    self.board[Coordinate(start.row, i)] = ship
            elif not horizontal and ship.length + start.row <= self.size:
                for i in range(start.row, ship.length + start.row):
                    if self.board[Coordinate(i, start.col)] is not None:
                        raise PlacementError("Ship already exists here.")
                for i in range(start.row, ship.length + start.row):
                    self.board[Coordinate(i, start.col)] = ship
            else:
                raise PlacementError("Out of bounds.")
        else:
            raise PlacementError("Out of bounds.")

    def receive_shot(self, coordinate: Coordinate) -> str:
        if coordinate in self.shots_taken:
            raise InvalidShotError("The square was already hit.")
        else:
            try:
                ship_to_hit = self.board[coordinate]
            except KeyError as e:
                raise InvalidShotError("Out of bounds!") from e
            self.shots_taken.add(coordinate)
            if ship_to_hit is None:
                return MISS
            else:
                ship_to_hit.hit()
                if ship_to_hit.is_sunk:
                    return SUNK
                else:
                    return HIT
