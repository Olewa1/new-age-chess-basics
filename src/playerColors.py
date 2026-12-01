

class PlayerColor():
    COLORS = {
        0 : 'white',
        1 : 'black',
        2 : 'red',
        3 : 'blue',
        4 : 'green'
    } 

    def __init__(self, color: int) -> None:
        self.number = color
        self.name = self.COLORS[color]