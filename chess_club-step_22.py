# === Stage 22: Просмотр истории ===
# Project: ChessClub
from datetime import date


def format_join_date(raw):
    if raw is None:
        return "n/a"
    try:
        return raw.strftime("%Y-%m-%d")
    except (AttributeError, TypeError):
        return str(raw)


def format_club(club):
    if club is None:
        return "—"
    return club.strip()


def format_player_history(player):
    name = getattr(player, "name", "?")
    rating = getattr(player, "rating", None)
    club = getattr(player, "club", None)
    joined = getattr(player, "joined", None)

    rating_str = "—" if rating is None else str(rating)
    club_str = format_club(club)
    joined_str = format_join_date(joined)

    lines = [
        f"name: {name}",
        f"rating: {rating_str}",
        f"club: {club_str}",
        f"joined: {joined_str}",
    ]

    return "\n".join(lines)


def format_player_history_compact(player):
    name = getattr(player, "name", "?")
    rating = getattr(player, "rating", None)
    club = getattr(player, "club", None)
    joined = getattr(player, "joined", None)

    rating_str = "—" if rating is None else str(rating)
    club_str = format_club(club)
    joined_str = format_join_date(joined)

    return f"{name} | {rating_str} | {club_str} | {joined_str}"


if __name__ == "__main__":
    sample = {
        "name": "Alice",
        "rating": 1450,
        "club": "Rookie House",
        "joined": date(2023, 5, 17),
    }
    print(format_player_history_compact(sample))
