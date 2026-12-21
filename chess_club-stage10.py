# === Stage 10: Поиск по нескольким словам ===
# Project: ChessClub
from datetime import date


def parse_search_terms(terms):
    """Split a search string into tokens, honouring exclusion prefixes.

    A term may optionally start with a single leading '-' which marks it as
    an exclusion. Tokens are returned as a tuple of (match, is_exclusion).
    """
    tokens = []
    for raw in terms.split():
        is_exclusion = False
        if raw.startswith('-'):
            is_exclusion = True
            raw = raw[1:]
        if not raw:
            continue
        tokens.append((raw, is_exclusion))
    return tuple(tokens)


def token_matches(token_value, field_value):
    """Return True when the search token is contained in the field value.

    Matching is case-insensitive and treats the field value as a single
    whitespace-separated string, so multi-word names are matched as one unit.
    """
    return token_value.lower() in field_value.lower()


def player_matches_all(match_tokens, exclusion_tokens, field_values):
    """Check whether a single player satisfies every inclusion/exclusion token.

    field_values is an iterable of strings (for example the player name and
    club). The search is AND over tokens and OR over the field values for each
    individual token.
    """
    for token_value, is_exclusion in match_tokens:
        matched = any(
            token_matches(token_value, field_value)
            for field_value in field_values
        )
        if is_exclusion and matched:
            return False
    return True


def find_players(players, search):
    """Return players whose searchable fields satisfy the given search string.

    A search string may contain one or more inclusion terms separated by
    spaces. Any term prefixed with '-' is treated as an exclusion, removing
    players that otherwise match.

    Searchable fields are the player name and club. The comparison is
    case-insensitive.
    """
    match_tokens = parse_search_terms(search)
    exclusion_tokens = [
        (value, is_exclusion)
        for value, is_exclusion in match_tokens
        if is_exclusion
    ]
    match_tokens = [
        (value, is_exclusion)
        for value, is_exclusion in match_tokens
        if not is_exclusion
    ]

    results = []
    for player in players:
        field_values = [
            str(player.name),
            str(player.club),
        ]
        if match_tokens and not any(
            token_matches(value, field_value)
            for value, _ in match_tokens
            for field_value in field_values
        ):
            continue
        if exclusion_tokens and player_matches_all(
            exclusion_tokens, exclusion_tokens, field_values
        ):
            continue
        results.append(player)
    return results
