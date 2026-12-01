
class BasicBoard ():
    def __init__(self, height: int, width: int, boardArray: list) -> None:
        self.height = height
        self.width = width
        self.boardArray = []

    # basic board dim is 8x8
    def setBasicBoard(self) -> None:
        self.height = 8
        self.width = 8
        self.boardArray = []

        for col in range(0, self.height):
            for row in range(0, self.width):

    # let the user define the board size if 12 dim = 12x12
    #def usrSetBasicBoard(self, size) -> None:
    #    self.height = size
    #    self.width = size