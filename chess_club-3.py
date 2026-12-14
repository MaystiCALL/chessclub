# === Stage 3: Хранилище в памяти ===
# Project: ChessClub
from datetime import date


class Player:
    def __init__(self, name, rating, club, joined):
        self.id = None
        self.name = name
        self.rating = rating
        self.club = club
        self.joined = joined

    def __repr__(self):
        return "Player(id=%r, name=%r, rating=%r, club=%r, joined=%r)" % (
            self.id, self.name, self.rating, self.club, self.joined,
        )


class PlayerStore:
    def __init__(self):
        self._players = {}

    def add(self, player):
        player.id = self._next_id()
        self._players[player.id] = player
        return player

    def get(self, player_id):
        return self._players.get(player_id)

    def list(self):
        return list(self._players.values())

    @staticmethod
    def _next_id():
        return len(PlayerStore._ALL_IDS) + 1

    @staticmethod
    def _register():
        PlayerStore._ALL_IDS = []
        PlayerStore._instance = PlayerStore()

    _ALL_IDS = []
    _instance = None

    @classmethod
    def instance(cls):
        if cls._instance is None:
            cls._register()
        return cls._instance


if __name__ == "__main__":
    store = PlayerStore.instance()

    p1 = Player("Alice", 1500, "Rookie", date(2023, 1, 15))
    store.add(p1)

    p2 = Player("Bob", 1800, "Club A", date(2022, 6, 1))
    store.add(p2)

    print("Added:", p1, p2)

    found = store.get(p1.id)
    print("Got by id:", found)

    print("List:")
    for player in store.list():
        print(" ", player)
