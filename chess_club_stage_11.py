# === Stage 11: Теги ===
# Project: ChessClub
from bisect import bisect_left, bisect_right

_TAG_SEPARATOR = ";"
_TAG_REPLACEMENT_CHAR = " "


class PlayerTag:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"PlayerTag({self.name!r})"

    def __eq__(self, other):
        return isinstance(other, PlayerTag) and self.name == other.name

    def __lt__(self, other):
        return self.name < other.name

    def __hash__(self):
        return hash(self.name)


def split_tags(tag_string):
    if not tag_string:
        return []
    return [tag.strip() for tag in tag_string.split(_TAG_SEPARATOR) if tag.strip()]


def join_tags(tags):
    return _TAG_SEPARATOR.join(tag for tag in tags if tag)


class PlayerTagCollection:
    def __init__(self):
        self._tags = []

    def add(self, tag):
        if tag in self._tags:
            return False
        self._tags.append(tag)
        self._tags.sort()
        return True

    def remove(self, tag):
        if tag in self._tags:
            self._tags.remove(tag)
            return True
        return False

    def contains(self, tag):
        return tag in self._tags

    def find(self, tag):
        index = bisect_left(self._tags, tag)
        if index < len(self._tags) and self._tags[index] == tag:
            return index
        return -1

    def find_all(self, tag):
        return [index for index in range(len(self._tags)) if self._tags[index] == tag]

    def delete_all(self, tag):
        indices = self.find_all(tag)
        for index in reversed(indices):
            del self._tags[index]
        return len(indices)

    def all(self):
        return list(self._tags)

    def count(self):
        return len(self._tags)

    def to_string(self):
        return join_tags(self._tags)

    def from_string(self, tag_string):
        for tag in split_tags(tag_string):
            self.add(tag)

    def __contains__(self, tag):
        return self.contains(tag)

    def __iter__(self):
        return iter(self._tags)

    def __len__(self):
        return len(self._tags)

    def __repr__(self):
        return f"PlayerTagCollection({self._tags!r})"
