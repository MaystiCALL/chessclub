# === Stage 21: История изменений ===
# Project: ChessClub
from datetime import date


class HistoryEntry:
    def __init__(self, changed_at, changed_by, reason):
        self.changed_at = changed_at
        self.changed_by = changed_by
        self.reason = reason

    def __repr__(self):
        return (
            f"HistoryEntry(date={self.changed_at.isoformat() if isinstance(self.changed_at, date) else self.changed_at}, "
            f"by={self.changed_by!r}, reason={self.reason!r})"
        )


def build_history(player_name, rating, club, join_date, changes):
    entries = []
    entries.append(
        HistoryEntry(join_date, player_name, "Player created")
    )
    for change in changes:
        entries.append(change)
    return entries


def print_history(history):
    print(f"History ({len(history)} entries):")
    for entry in history:
        print(f"  - {entry.changed_at}: {entry.changed_by} - {entry.reason}")


if __name__ == "__main__":
    demo_changes = [
        HistoryEntry(
            date(2024, 1, 15), "admin", "Rating updated to 1500"
        ),
        HistoryEntry(
            date(2024, 2, 20), "admin", "Club changed to Grandmasters"
        ),
    ]
    history = build_history(
        "Alice", 1200, "Beginners", date(2023, 11, 1), demo_changes
    )
    print_history(history)
