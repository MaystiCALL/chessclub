# === Stage 23: Общая сводка ===
# Project: ChessClub
from collections import Counter


def summarize_players(players):
    if not players:
        return {
            "total": 0,
            "by_rating": {},
            "latest": [],
        }

    by_rating = Counter()
    for player in players:
        by_rating[player["rating"]] += 1

    latest = sorted(players, key=lambda p: p["join_date"], reverse=True)

    return {
        "total": len(players),
        "by_rating": dict(by_rating),
        "latest": latest,
    }
