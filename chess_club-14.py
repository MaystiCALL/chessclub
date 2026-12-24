# === Stage 14: Быстрые фильтры ===
# Project: ChessClub
from datetime import date, timedelta


def is_today(record: dict) -> bool:
    if "join_date" not in record:
        return False
    try:
        d = date.fromisoformat(record["join_date"])
    except ValueError:
        return False
    return d == date.today()


def is_this_week(record: dict) -> bool:
    if "join_date" not in record:
        return False
    try:
        d = date.fromisoformat(record["join_date"])
    except ValueError:
        return False
    today = date.today()
    start = today - timedelta(days=today.weekday())
    return start <= d <= today


def is_overdue(record: dict) -> bool:
    if "join_date" not in record:
        return False
    if "membership_end" not in record:
        return False
    try:
        end = date.fromisoformat(record["membership_end"])
    except ValueError:
        return False
    return end < date.today()


def filter_today(players: list) -> list:
    return [p for p in players if is_today(p)]


def filter_this_week(players: list) -> list:
    return [p for p in players if is_this_week(p)]


def filter_overdue(players: list) -> list:
    return [p for p in players if is_overdue(p)]
