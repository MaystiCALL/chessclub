# === Stage 19: Статусы записей ===
# Project: ChessClub
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import date


class PlayerLifecycleError(ValueError):
    """Raised when an invalid lifecycle transition is requested."""


@dataclass(frozen=True)
class LifecycleStatus:
    value: str

    def __str__(self) -> str:
        return self.value


# The lifecycle of a ChessClub player.
# A player begins as a recruit, then becomes an active member,
# and may eventually graduate to a legendary status.
PLAYER_LIFECYCLE: tuple[LifecycleStatus, ...] = (
    LifecycleStatus("recruit"),
    LifecycleStatus("active"),
    LifecycleStatus("legend"),
)

# The table of allowed transitions between player lifecycle statuses.
# Each entry is a (from_status, to_status) pair.
ALLOWED_PLAYER_TRANSITIONS: frozenset[frozenset[LifecycleStatus]] = frozenset(
    {
        frozenset({PLAYER_LIFECYCLE[0], PLAYER_LIFECYCLE[1]}),
        frozenset({PLAYER_LIFECYCLE[1], PLAYER_LIFECYCLE[2]}),
    }
)


def is_valid_transition(
    current: LifecycleStatus, target: LifecycleStatus
) -> bool:
    """Return True if moving from current to target is allowed."""
    return frozenset({current, target}) in ALLOWED_PLAYER_TRANSITIONS


@dataclass
class Player:
    name: str
    rating: int = 1500
    club: str = ""
    join_date: date | None = None
    status: LifecycleStatus = field(default_factory=lambda: LifecycleStatus("recruit"))

    def can_transition_to(self, target: LifecycleStatus) -> bool:
        return is_valid_transition(self.status, target)

    def transition_to(self, target: LifecycleStatus) -> LifecycleStatus:
        if not is_valid_transition(self.status, target):
            raise PlayerLifecycleError(
                f"Invalid transition from '{self.status.value}' "
                f"to '{target.value}'"
            )
        self.status = target
        return self.status


# Example usage of the lifecycle system.
if __name__ == "__main__":
    new_player = Player(name="Alice", club="Rookie Knights")
    print(f"Initial status: {new_player.status.value}")

    new_player.transition_to(LifecycleStatus("active"))
    print(f"Current status: {new_player.status.value}")

    new_player.transition_to(LifecycleStatus("legend"))
    print(f"Final status: {new_player.status.value}")

    # Attempting an invalid transition will raise an error.
    try:
        new_player.transition_to(LifecycleStatus("recruit"))
    except PlayerLifecycleError as exc:
        print(f"Transition failed: {exc}")
