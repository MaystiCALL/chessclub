# === Stage 15: Поиск дубликатов ===
# Project: ChessClub
from datetime import date


def normalize_name(name: str) -> str:
    parts = [segment.strip() for segment in name.split()]
    return " ".join(part.title() for part in parts if part)


def normalize_rating(rating: int) -> int:
    return int(rating)


def normalize_club(club: str) -> str:
    return normalize_name(club).lower()


def normalize_join_date(join_date: date) -> str:
    return join_date.isoformat()


def _make_key(entity: dict) -> tuple:
    return (
        normalize_name(entity.get("name", "")),
        normalize_rating(entity.get("rating", 0)),
        normalize_club(entity.get("club", "")),
        normalize_join_date(entity.get("join_date", date.min)),
    )


def find_duplicate_players(players: list) -> set:
    seen_keys = set()
    duplicates = set()
    for player in players:
        key = _make_key(player)
        if key in seen_keys:
            duplicates.add(player.get("name", ""))
        else:
            seen_keys.add(key)
    return duplicates


def group_players_by_normalized(players: list) -> dict:
    groups = {}
    for player in players:
        key = _make_key(player)
        groups.setdefault(key, []).append(player.get("name", ""))
    return groups
