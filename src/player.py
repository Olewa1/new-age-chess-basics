from playerColors import PlayerColor

class Player():
    def __init__(self, name: str, color: int) -> None:
        if not isinstance(name, str):
            raise TypeError("Player name must be a string")
        if not isinstance(color, int):
            raise TypeError("Player color must be an integer")

        self.name = name
        self.color = PlayerColor(color)