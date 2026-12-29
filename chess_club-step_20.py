# === Stage 20: Смена статуса ===
# Project: ChessClub
from datetime import date

class PlayerStatus:
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"
    RETIRED = "retired"

class TransitionError(Exception):
    pass

class Player:
    def __init__(self, name, rating, club, join_date):
        self.name = name
        self.rating = rating
        self.club = club
        self.join_date = join_date
        self.status = PlayerStatus.ACTIVE

    def change_status(self, new_status, reason):
        valid_transitions = {
            PlayerStatus.ACTIVE: {
                PlayerStatus.INACTIVE,
                PlayerStatus.SUSPENDED,
                PlayerStatus.RETIRED,
            },
            PlayerStatus.INACTIVE: {
                PlayerStatus.ACTIVE,
                PlayerStatus.RETIRED,
            },
            PlayerStatus.SUSPENDED: {
                PlayerStatus.ACTIVE,
                PlayerStatus.INACTIVE,
                PlayerStatus.RETIRED,
            },
            PlayerStatus.RETIRED: set(),
        }

        if new_status not in valid_transitions.get(self.status, set()):
            raise TransitionError(
                f"Invalid transition from {self.status} to {new_status}"
            )

        if not reason or not reason.strip():
            raise TransitionError("Reason cannot be empty")

        self.status = new_status
        self.last_status_change = date.today()
        self.status_reason = reason.strip()
        return self.status
