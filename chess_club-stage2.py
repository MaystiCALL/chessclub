# === Stage 2: Проверка полей ===
# Project: ChessClub
def normalize_player_input(name, rating, club, join_date):
    name = name.strip()
    if not name:
        raise ValueError("Player name cannot be empty.")
    if len(name) > 100:
        raise ValueError("Player name must not exceed 100 characters.")
    if not name[0].isalpha():
        raise ValueError("Player name must start with a letter.")

    rating = int(rating)
    if rating < 0:
        raise ValueError("Rating must not be negative.")
    if rating > 3000:
        raise ValueError("Rating must not exceed 3000.")

    club = club.strip()
    if not club:
        raise ValueError("Club name cannot be empty.")

    join_date = _parse_join_date(join_date)
    return name, rating, club, join_date


def _parse_join_date(join_date):
    join_date = join_date.strip()
    if not join_date:
        raise ValueError("Join date cannot be empty.")
    try:
        return datetime.strptime(join_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Join date must be in YYYY-MM-DD format.")


class PlayerValidationError(Exception):
    pass
