# === Stage 9: Текстовый поиск ===
# Project: ChessClub
import re


class Player:
    def __init__(self, name, rating, club, join_date):
        self.name = name
        self.rating = rating
        self.club = club
        self.join_date = join_date

    def __repr__(self):
        return (
            f"Player(name={self.name!r}, rating={self.rating}, "
            f"club={self.club!r}, join_date={self.join_date!r})"
        )


def find_players(players, query):
    query_lower = query.lower()
    results = []
    for player in players:
        text_fields = [player.name, player.club, player.join_date]
        if any(query_lower in field.lower() for field in text_fields):
            results.append(player)
    return results


def render_search_results(players, query):
    query_lower = query.lower()
    lines = []
    lines.append(f"Search results for '{query}':")
    lines.append("-" * 40)
    found = 0
    for player in players:
        text_fields = [player.name, player.club, player.join_date]
        matches = [field for field in text_fields if query_lower in field.lower()]
        if matches:
            found += 1
            line = f"[{player.name}] {player.rating} | {player.club} | {player.join_date}"
            for field in matches:
                highlight = field.replace(
                    field.lower(),
                    f"{'\033[93m' + field.lower() + '\033[0m'}" if field.lower() == field.lower() else field,
                )
                line += f"  <<< {highlight}"
            lines.append(line)
    lines.append("-" * 40)
    lines.append(f"Total matches: {found}")
    return "\n".join(lines)


def demo():
    players = [
        Player("Alice", 1500, "New York", "2023-01-15"),
        Player("Bob", 1650, "London", "2022-06-01"),
        Player("Carlos", 1420, "Madrid", "2021-11-20"),
        Player("Diana", 1780, "New York", "2024-02-10"),
    ]
    query = "new york"
    print(render_search_results(players, query))


if __name__ == "__main__":
    demo()
