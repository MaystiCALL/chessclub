# === Stage 6: Генерация идентификаторов ===
# Project: ChessClub
"""
chessclub/id_generator.py

Module for generating unique identifiers for ChessClub entities.
Uses a project prefix and checks for collisions to keep every id unique.
"""

PROJECT_PREFIX = "cc"


class IdentifierError(Exception):
    """Raised when an identifier cannot be generated or is invalid."""


def _sanitize(value):
    """Turn an arbitrary string into a safe id fragment."""
    if not isinstance(value, str):
        value = str(value)
    fragment = "".join(ch for ch in value if ch.isalnum() or ch == "_")
    fragment = fragment.strip("_").lower()
    return fragment or "entity"


def generate_id(collection, entity_name):
    """
    Build a unique identifier for an entity.

    The id has the form 'cc_<name>_<counter>' where <counter> is the
    smallest number that keeps the id unique inside the given collection.

    Args:
        collection: a mapping-like container of existing ids (set or dict).
        entity_name: the human-readable name used to build the id.

    Returns:
        A unique string identifier.

    Raises:
        IdentifierError: if the entity_name is empty.
    """
    if not entity_name or not str(entity_name).strip():
        raise IdentifierError("entity_name must be a non-empty string")

    fragment = _sanitize(entity_name)
    counter = 1
    while True:
        candidate = f"{PROJECT_PREFIX}_{fragment}_{counter}"
        if candidate not in collection:
            return candidate
        counter += 1


def reserve_id(collection, entity_name):
    """
    Reserve an id without returning it, so it cannot be reused later.

    Useful when the caller wants to compute the id first and then
    register the entity. Raises IdentifierError on failure.
    """
    id_value = generate_id(collection, entity_name)
    collection.add(id_value)
    return id_value


def is_valid_id(identifier):
    """Return True if identifier looks like a generated ChessClub id."""
    if not isinstance(identifier, str):
        return False
    return identifier.startswith(f"{PROJECT_PREFIX}_") and "_" in identifier[1:]
