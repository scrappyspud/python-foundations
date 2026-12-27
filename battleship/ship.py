class Ship:
    def __init__(self, name: str, length: int) -> None:
        self.name = name
        self.length = length
        self.times_hit = 0

    @property
    def length(self) -> int:
        return self._length

    @length.setter
    def length(self, length: int) -> None:
        if length < 1:
            raise ValueError("Length can't be less than 1.")
        self._length = length

    @property
    def is_sunk(self) -> bool:
        return self.times_hit == self.length

    def hit(self) -> None:
        self.times_hit += 1


def standard_fleet() -> list[Ship]:
    return [
        Ship("Carrier", 5),
        Ship("Battleship", 4),
        Ship("Cruiser", 3),
        Ship("Submarine", 3),
        Ship("Destroyer", 2),
    ]
