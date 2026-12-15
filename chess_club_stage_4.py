# === Stage 4: Редактирование записей ===
# Project: ChessClub
from datetime import date

ALLOWED_PLAYER_FIELDS = ("name", "rating", "club", "joined_date")

class PlayerEditError(Exception):
    pass

def edit_player(player_id, changes):
    players = _load_players()
    try:
        index = _find_index(players, player_id)
    except ValueError:
        raise PlayerEditError(f"No player with id {player_id}")

    for field in changes:
        if field not in ALLOWED_PLAYER_FIELDS:
            raise PlayerEditError(
                f"Field '{field}' is not a valid player field"
            )

    for field, value in changes.items():
        players[index][field] = value

    _save_players(players)
    return players[index]

def _load_players():
    path = "players.json"
    if not _file_exists(path):
        return []
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)

def _save_players(players):
    with open("players.json", "w", encoding="utf-8") as handle:
        json.dump(players, handle, ensure_ascii=False, indent=2)

def _find_index(players, player_id):
    for index, entry in enumerate(players):
        if entry["id"] == player_id:
            return index
    raise ValueError("not found")

def _file_exists(path):
    return os.path.exists(path)
