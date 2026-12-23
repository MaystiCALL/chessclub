# === Stage 13: Постраничный вывод ===
# Project: ChessClub
"""ChessClub pagination module: page-based access to the player list."""

from dataclasses import dataclass
from typing import Callable, Iterable, List, Sequence, TypeVar

T = TypeVar("T")


@dataclass(frozen=True)
class Page:
    """A single page of results with the requested slice of items."""

    items: Sequence[T]
    page: int
    page_size: int
    total: int
    total_pages: int

    def __len__(self) -> int:
        return len(self.items)


def paginate(
    data: Iterable[T],
    page: int = 1,
    page_size: int = 10,
) -> Page:
    """Return a Page containing the requested slice of data.

    Args:
        data: The full collection to paginate over.
        page: One-based page number to return (default 1).
        page_size: Number of items per page; must be positive.

    Returns:
        A Page holding the items for the requested page.

    Raises:
        ValueError: If page_size is not a positive integer.
    """
    if page_size <= 0:
        raise ValueError("page_size must be a positive integer")
    if page < 1:
        raise ValueError("page must be >= 1")

    total = 0
    for _ in data:
        total += 1

    total_pages = (total + page_size - 1) // page_size
    if page > total_pages:
        return Page(items=(), page=page, page_size=page_size, total=total, total_pages=total_pages)

    offset = (page - 1) * page_size
    chunk = list(data)[offset:offset + page_size]
    return Page(items=chunk, page=page, page_size=page_size, total=total, total_pages=total_pages)


def player_pages(players: Sequence[T], page: int = 1, page_size: int = 10) -> Page:
    """Convenience helper to paginate the player collection."""
    return paginate(players, page=page, page_size=page_size)


def get_page(
    data: Sequence[T],
    page: int,
    page_size: int,
    fetch: Callable[[int, int], Sequence[T]],
) -> Page:
    """Paginate a sequence using a custom fetcher for the requested slice.

    Args:
        data: The full collection for computing totals.
        page: One-based page number to return.
        page_size: Number of items per page.
        fetch: Callable returning the slice for the given offset and size.

    Returns:
        A Page built from the fetched slice and computed totals.
    """
    total = len(data)
    total_pages = (total + page_size - 1) // page_size
    if page < 1 or page > total_pages:
        return Page(items=(), page=page, page_size=page_size, total=total, total_pages=total_pages)
    fetched = fetch((page - 1) * page_size, page_size)
    return Page(items=list(fetched), page=page, page_size=page_size, total=total, total_pages=total_pages)


def iter_pages(
    data: Sequence[T],
    page_size: int,
    callback: Callable[[Page], None],
) -> None:
    """Invoke callback once for every page of the given size.

    Args:
        data: The full collection to iterate over in pages.
        page_size: Number of items per page.
        callback: Called with each Page; receives the current page object.
    """
    total_pages = len(data) // page_size + (1 if len(data) % page_size else 0)
    for page in range(1, total_pages + 1):
        offset = (page - 1) * page_size
        callback(paginate(data, page=page, page_size=page_size))


if __name__ == "__main__":
    sample = list(range(23))
    for page in iter_pages(sample, page_size=5, callback=lambda p: None):
        print(f"page={p.page} size={len(p)} total={p.total}")
    result = paginate(sample, page=3, page_size=5)
    print(f"page={result.page} size={len(result)} total={result.total}")
    print(f"page={result.page} page_size={result.page_size} total_pages={result.total_pages}")
