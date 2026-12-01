"""
This is where the game will run and be initialized
"""

from player import Player 

def create_players(count: int) -> list[Player]:
    if count not in (1, 2):
        raise ValueError("Choose one or two players")

    players = []
    for color in range(count):
        name = input(f"Enter name for player {color + 1}: ").strip()
        players.append(Player(name, color))

    return players


if __name__ == "__main__":
    players = create_players(2)  # Use 1 for a single player
    for player in players:
        print(f"{player.name} plays {player.color.name}")