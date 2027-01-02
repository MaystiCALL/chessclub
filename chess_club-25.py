# === Stage 25: Рейтинг Эло ===
# Project: ChessClub
from datetime import date


def elo_after_game(player_elo: int, opponent_elo: int, result: str) -> int:
    """Return the new Elo rating for player_elo after a game.

    result is 'win', 'loss', or 'draw'. K-factor is fixed at 32.
    """
    K = 32

    if result == "win":
        expected = 1.0 / (1 + 10 ** ((opponent_elo - player_elo) / 400))
        score = 1.0
    elif result == "loss":
        expected = 1.0 / (1 + 10 ** ((opponent_elo - player_elo) / 400))
        score = 0.0
    elif result == "draw":
        expected = 1.0 / (1 + 10 ** ((opponent_elo - player_elo) / 400))
        score = 0.5
    else:
        raise ValueError(f"Invalid result: {result!r}. Expected 'win', 'loss', or 'draw'.")

    new_elo = player_elo + K * (score - expected)
    return int(round(new_elo))


if __name__ == "__main__":
    stronger = elo_after_game(1600, 1400, "win")
    weaker = elo_after_game(1400, 1600, "loss")
    mid = elo_after_game(1500, 1500, "draw")
    print(f"Stronger after win: {stronger}")
    print(f"Weaker after loss: {weaker}")
    print(f"Mid after draw: {mid}")
