class Ship:
    def __init__(self, name: str, length: int) -> None:
        self.name = name
        self.length = length
        self.is_sunk = False

    @property
    def length(self) -> int:
        return self._length

    @length.setter
    def length(self, length: int) -> None:
        if length < 1:
            raise ValueError("Length can't be less than 1.")
        self._length = length

    def hit(self):
        self._length -= 1
        if self.length == 0:
            self.is_sunk = True
