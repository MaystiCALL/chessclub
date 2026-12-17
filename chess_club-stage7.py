# === Stage 7: Фильтрация записей ===
# Project: ChessClub
from datetime import date


def filter_players_by_rating(players, min_rating, max_rating=None):
    """Return players whose rating is within [min_rating, max_rating].

    If max_rating is None, only the lower bound is applied.
    """
    if max_rating is None:
        return [p for p in players if p.rating >= min_rating]
    return [p for p in players if min_rating <= p.rating <= max_rating]


def filter_players_by_join_date(players, start_date, end_date=None):
    """Return players who joined between start_date and end_date (inclusive).

    If end_date is None, only the start bound is applied.
    """
    if end_date is None:
        return [p for p in players if p.join_date >= start_date]
    return [p for p in players if start_date <= p.join_date <= end_date]


def filter_players(players, min_rating, max_rating=None,
                   start_date=None, end_date=None):
    """Filter players by rating range and/or join date range.

    All provided criteria must match. Missing criteria are ignored.
    """
    rating_filtered = filter_players_by_rating(players, min_rating, max_rating)
    if start_date is not None or end_date is not None:
        date_filtered = filter_players_by_join_date(
            rating_filtered, start_date, end_date)
        return date_filtered
    return rating_filtered
