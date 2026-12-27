# === Stage 17: Массовое обновление ===
# Project: ChessClub
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Player:
    name: str
    rating: int
    club: str = "Independent"
    joined: date = field(default_factory=date)


class PlayerStore:
    def __init__(self):
        self._players = {}

    def add(self, player):
        self._players[player.name] = player

    def find_all(self):
        return list(self._players.values())

    def update_selected(self, predicate, changes):
        for player in self.find_all():
            if predicate(player):
                changes(player)
                self._players[player.name] = player

    def preview(self, predicate):
        return [p for p in self.find_all() if predicate(p)]


def club_upgrade(store, club, delta, cutoff=None):
    def predicate(player):
        if player.club != club:
            return False
        if cutoff is not None and player.joined > cutoff:
            return False
        return True

    def change(player):
        player.rating += delta

    store.update_selected(predicate, change)
    return store.preview(predicate)


def rating_floor(store, minimum):
    def predicate(player):
        return player.rating < minimum

    def change(player):
        player.rating = minimum

    store.update_selected(predicate, change)
    return store.preview(predicate)


def active_members(store, club):
    def predicate(player):
        return player.club == club

    def change(player):
        player.rating = max(player.rating - 5, 100)

    store.update_selected(predicate, change)
    return store.preview(predicate)


if __name__ == "__main__":
    store = PlayerStore()
    store.add(Player("Alice", 1500, "Rook", date(2020, 1, 15)))
    store.add(Player("Bob", 1200, "Rook", date(2021, 6, 1)))
    store.add(Player("Carol", 1800, "Bishop", date(2022, 3, 10)))
    store.add(Player("Dave", 1350, "Rook", date(2019, 11, 5)))

    print("Before:", [(p.name, p.rating) for p in store.find_all()])

    upgraded = club_upgrade(store, "Rook", 30, cutoff=date(2021, 1, 1))
    print("Upgraded:", [(p.name, p.rating) for p in upgraded])

    print("After:", [(p.name, p.rating) for p in store.find_all()])
