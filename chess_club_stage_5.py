# === Stage 5: Удаление и восстановление ===
# Project: ChessClub
from datetime import datetime


class SoftDeletedPlayer:
    """Player with soft-delete support and restore capability."""

    def __init__(self, name, rating, club, joined_date):
        self.name = name
        self.rating = rating
        self.club = club
        self.joined_date = joined_date
        self.is_deleted = False

    def delete(self):
        """Mark player as soft-deleted without removing data."""
        self.is_deleted = True

    def restore(self):
        """Reverse a soft-delete, making the player active again."""
        self.is_deleted = False

    def __repr__(self):
        status = "deleted" if self.is_deleted else "active"
        return f"<SoftDeletedPlayer {self.name!r} rating={self.rating} club={self.club!r} status={status}>"


def create_player_repository():
    """Return a simple in-memory repository with soft-delete features."""

    repository = []
    counter = 0

    def _next_id():
        nonlocal counter
        counter += 1
        return counter

    def add(player):
        player.id = _next_id()
        repository.append(player)
        return player.id

    def get(player_id):
        for player in repository:
            if player.id == player_id:
                return player
        return None

    def get_active(player_id):
        """Return player only if it is not soft-deleted."""
        player = get(player_id)
        if player is not None and not player.is_deleted:
            return player
        return None

    def delete(player_id):
        """Soft-delete: mark player as deleted and detach from active view."""
        player = get(player_id)
        if player is not None:
            player.delete()
        return player is not None

    def restore(player_id):
        """Restore a previously soft-deleted player."""
        player = get(player_id)
        if player is not None:
            player.restore()
        return player is not None

    def list_active():
        """List only non-deleted players."""
        return [p for p in repository if not p.is_deleted]

    return {
        "add": add,
        "get": get,
        "get_active": get_active,
        "delete": delete,
        "restore": restore,
        "list_active": list_active,
    }


def demo_soft_delete():
    repo = create_player_repository()

    alice = SoftDeletedPlayer("Alice", 1200, "Rookie Club", datetime(2023, 1, 15))
    bob = SoftDeletedPlayer("Bob", 1500, "Rookie Club", datetime(2023, 2, 20))
    repo["add"](alice)
    repo["add"](bob)

    print("Active before delete:", [p.name for p in repo["list_active"]])

    repo["delete"](alice.id)
    print("Active after delete:", [p.name for p in repo["list_active"]])
    print("Retrieve deleted (get):", repo["get"](alice.id))
    print("Retrieve deleted (get_active):", repo["get_active"](alice.id))

    repo["restore"](alice.id)
    print("Active after restore:", [p.name for p in repo["list_active"]])

    print("Bob:", repo["get"](bob.id))


if __name__ == "__main__":
    demo_soft_delete()
