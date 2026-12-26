# === Stage 16: Слияние записей ===
# Project: ChessClub
"""Stage 16: merge two player records with a field-by-field winner selection."""


def merge_players(first, second):
    """Combine two player records, field by field, returning a new record.

    Each field is resolved by a provided callback. The callbacks receive
    the value from the first record and the value from the second record
    and must return the value that wins for the merged record.

    Args:
        first: source record, a mapping of field name to value.
        second: source record, a mapping of field name to value.

    Returns:
        a new mapping with the merged fields.
    """

    field_names = sorted(set(first) | set(second))
    resolved = {}
    for field in field_names:
        first_value = first.get(field)
        second_value = second.get(field)
        winner = resolve_field(field, first_value, second_value)
        resolved[field] = winner
    return resolved


def resolve_field(field, first_value, second_value):
    """Pick the winning value for one field.

    The winning rule is supplied by the caller through the ``winner_for``
    callable. If no rule is supplied, the first non-empty value is used.

    Args:
        field: the name of the field being resolved.
        first_value: value from the first record.
        second_value: value from the second record.

    Returns:
        the value that wins for this field.
    """

    if winner_for is not None:
        return winner_for(field, first_value, second_value)
    if first_value not in (None, "", [], {}):
        return first_value
    if second_value not in (None, "", [], {}):
        return second_value
    return None


winner_for = None


player_one = {
    "name": "Aron",
    "rating": 2700,
    "club": "Oslo",
    "joined": "2019-05-01",
}

player_two = {
    "name": "Magnus",
    "rating": 2850,
    "club": "Trondheim",
    "joined": "2020-09-12",
}


def choose_name(first_value, second_value):
    return second_value if second_value else first_value


def choose_rating(first_value, second_value):
    return max(first_value, second_value)


def choose_club(first_value, second_value):
    return first_value if first_value else second_value


def choose_joined(first_value, second_value):
    return first_value if first_value else second_value


winner_for = {
    "name": choose_name,
    "rating": choose_rating,
    "club": choose_club,
    "joined": choose_joined,
}


merged_player = merge_players(player_one, player_two)


if __name__ == "__main__":
    for field in merged_player:
        print(f"{field}: {merged_player[field]}")
