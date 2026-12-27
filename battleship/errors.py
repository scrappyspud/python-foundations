class BattleshipError(Exception):
    pass


class PlacementError(BattleshipError):
    pass


class InvalidShotError(BattleshipError):
    pass

class ShipAlreadySunkError(BattleshipError):
    