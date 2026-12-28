# === Stage 18: Избранное ===
# Project: ChessClub
from datetime import date


class FavoriteManager:
    """Manages the favorite flag for players and maintains a list of
    favorites. This module is self-contained and uses only the standard
    library. All identifiers, comments, and strings are in English."""

    def __init__(self):
        self._favorites = []

    def add_favorite(self, player):
        """Mark a player as favorite. Adding a player that is already
        marked as favorite is a no-op."""
        if player not in self._favorites:
            self._favorites.append(player)

    def remove_favorite(self, player):
        """Remove the favorite flag from a player. If the player is not
        currently marked as favorite, this method does nothing."""
        try:
            self._favorites.remove(player)
        except ValueError:
            pass

    def is_favorite(self, player):
        """Return True if the given player is currently marked as
        favorite, otherwise return False."""
        return player in self._favorites

    def get_favorites(self):
        """Return a copy of the list of players marked as favorite."""
        return list(self._favorites)

    def clear_favorites(self):
        """Remove all favorite flags. The internal list is emptied."""
        self._favorites.clear()

    def count_favorites(self):
        """Return the number of players currently marked as favorite."""
        return len(self._favorites)
