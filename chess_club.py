# === Stage 1: Каркас модуля ===
# Project: ChessClub
from dataclasses import dataclass
from datetime import date


@dataclass
class Player:
    name: str
    rating: int
    club: str
    join_date: date


def create_demo_players() -> list[Player]:
    return [
        Player(name="Alice", rating=1500, club="Rookie", join_date=date(2023, 1, 15)),
        Player(name="Bob", rating=1850, club="Rookie", join_date=date(2023, 2, 3)),
        Player(name="Carol", rating=2100, club="Intermediate", join_date=date(2022, 11, 20)),
        Player(name="Dave", rating=1650, club="Rookie", join_date=date(2024, 5, 9)),
    ]


def main() -> None:
    players = create_demo_players()
    print("ChessClub - welcome players:")
    for player in players:
        print(f"  {player.name} (rating {player.rating}, "
              f"club {player.club}, joined {player.join_date})")


if __name__ == "__main__":
    main()
