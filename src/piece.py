"""
The basic class of a piece in the game
"""

from player import Player

class Piece:
    def __init__(
            self, name: str, health: int, attack: int, defense: int, owner: Player
            ) -> None:
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        self.owner = owner