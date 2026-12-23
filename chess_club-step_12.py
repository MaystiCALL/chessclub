# === Stage 12: Группировка ===
# Project: ChessClub
from collections import Counter


def group_players_by_rating(players):
    return Counter(player["rating"] for player in players)


def count_in_rating_group(players, rating):
    return group_players_by_rating(players).get(rating, 0)


def rating_distribution(players):
    groups = group_players_by_rating(players)
    return sorted(groups.items())


def report_rating_groups(players):
    groups = group_players_by_rating(players)
    total = len(players)
    lines = ["Rating groups:", "Total players:", str(total), ""]
    for rating, size in sorted(groups.items()):
        lines.append(f"  {rating}: {size}")
    return "\n".join(lines)


def most_common_rating(players, limit=5):
    return group_players_by_rating(players).most_common(limit)


def players_in_rating_range(players, low, high):
    groups = group_players_by_rating(players)
    return sum(size for rating, size in groups.items() if low <= rating <= high)


def rating_group_summary(players):
    groups = group_players_by_rating(players)
    if not groups:
        return {"count": 0, "distinct": 0, "groups": {}}
    distinct = len(groups)
    total = sum(groups.values())
    return {"count": total, "distinct": distinct, "groups": dict(groups)}
