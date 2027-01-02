# === Stage 26: Месячный отчёт ===
# Project: ChessClub
import calendar
from collections import Counter


def month_name(year, month):
    return calendar.month_name[month]


def summarize_month(parties, year, month):
    players = set()
    results = Counter()
    for party in parties:
        if party["year"] == year and party["month"] == month:
            players.add(party["player_id"])
            results[party["result"]] += 1
    total_games = sum(results.values())
    avg_change = 0
    if players:
        ratings = []
        for player_id in players:
            rating = next(
                (p["rating"] for p in parties if p["player_id"] == player_id), None
            )
            if rating is not None:
                ratings.append(rating)
        avg_change = sum(ratings) // len(ratings) if ratings else 0
    return {
        "month": month_name(year, month),
        "year": year,
        "games": total_games,
        "results": dict(results),
        "active_players": len(players),
        "average_rating": avg_change,
    }


def compare_with_previous_month(current, parties, year, month):
    previous_month = month - 1 if month > 1 else 12
    previous_year = year - 1 if month == 12 else year
    previous = summarize_month(parties, previous_year, previous_month)
    delta_games = current["games"] - previous["games"]
    delta_players = current["active_players"] - previous["active_players"]
    return {
        "month": current["month"],
        "year": current["year"],
        "games": current["games"],
        "previous_games": previous["games"],
        "games_change": delta_games,
        "active_players": current["active_players"],
        "previous_active_players": previous["active_players"],
        "players_change": delta_players,
    }


def monthly_report(parties, year, month):
    current = summarize_month(parties, year, month)
    comparison = compare_with_previous_month(current, parties, year, month)
    return {**current, **comparison}


if __name__ == "__main__":
    demo = [
        {"player_id": "p1", "year": 2024, "month": 3, "result": "win"},
        {"player_id": "p2", "year": 2024, "month": 3, "result": "loss"},
        {"player_id": "p3", "year": 2024, "month": 3, "result": "draw"},
        {"player_id": "p1", "year": 2024, "month": 2, "result": "win"},
        {"player_id": "p2", "year": 2024, "month": 2, "result": "draw"},
    ]
    print(monthly_report(demo, 2024, 3))
