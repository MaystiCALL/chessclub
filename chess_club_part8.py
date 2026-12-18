# === Stage 8: Сортировка записей ===
# Project: ChessClub
from datetime import datetime

def sort_players_by_name(players):
    return sorted(players, key=lambda player: player["name"])

def sort_players_by_join_date(players):
    return sorted(players, key=lambda player: player["join_date"])

def sort_players_by_name_desc(players):
    return sorted(players, key=lambda player: player["name"], reverse=True)

def sort_players_by_join_date_desc(players):
    return sorted(players, key=lambda player: player["join_date"], reverse=True)

def sort_players_by_name_then_join_date(players):
    return sorted(players, key=lambda player: (player["name"], player["join_date"]))

def sort_players_by_name_then_join_date_desc(players):
    return sorted(players, key=lambda player: (player["name"], player["join_date"]), reverse=True)

if __name__ == "__main__":
    players = [
        {"name": "Alice", "rating": 1500, "club": "ChessClub", "join_date": datetime(2023, 1, 15)},
        {"name": "Bob", "rating": 1600, "club": "ChessClub", "join_date": datetime(2022, 5, 10)},
        {"name": "Charlie", "rating": 1400, "club": "ChessClub", "join_date": datetime(2023, 3, 20)},
        {"name": "David", "rating": 1700, "club": "ChessClub", "join_date": datetime(2021, 11, 5)},
    ]

    print("Sorted by name (ascending):")
    for player in sort_players_by_name(players):
        print(player["name"], player["rating"])

    print("\nSorted by name (descending):")
    for player in sort_players_by_name_desc(players):
        print(player["name"], player["rating"])

    print("\nSorted by join date (ascending):")
    for player in sort_players_by_join_date(players):
        print(player["name"], player["join_date"])

    print("\nSorted by join date (descending):")
    for player in sort_players_by_join_date_desc(players):
        print(player["name"], player["join_date"])

    print("\nSorted by name then join date (ascending):")
    for player in sort_players_by_name_then_join_date(players):
        print(player["name"], player["join_date"])

    print("\nSorted by name then join date (descending):")
    for player in sort_players_by_name_then_join_date_desc(players):
        print(player["name"], player["join_date"])
