"""A keep of parsed values beside the response cache (§6, ADR-0075).

``MemoryCache`` holds an answer's body, so a hit is parsed again, and a download never touches
it. A source whose parse is slow keeps the parsed value here, under a key of its own.
"""

import math
import threading
import time
import weakref
from collections.abc import Callable, Hashable
from typing import Any

from xippios.core.client._core import Answer

__all__ = ["ParsedKeep"]

_KEEPS: "weakref.WeakSet[ParsedKeep[Any]]" = weakref.WeakSet()
"""Every live ``ParsedKeep``, for the testing plugin's clearing between tests (ADR-0075)."""
_KEEPS_LOCK = threading.Lock()


def _clear_every_keep() -> None:
    """Drop every live ``ParsedKeep``'s values; the testing plugin calls it around each test."""
    with _KEEPS_LOCK:
        keeps = list(_KEEPS)
    for keep in keeps:
        keep.clear()


class ParsedKeep[T]:
    """Parsed values kept in memory between calls, shareable across threads and loops.

    A wrapper asks the keep before its request and hands it what it parsed after it, as the
    ``Answer`` that it returns::

        REGIONS = ParsedKeep[list[Region]](lifetime=86400.0, maxsize=1)

        async def get_regions() -> Answer[list[Region]]:
            kept = REGIONS.get("regions")
            if kept is None:
                kept = await client.get_answer(
                    "/v1/regions", parse=list[Region], endpoint="regions"
                )
                REGIONS.set("regions", kept)
            return kept

    A second call within the lifetime sends no request, parses nothing and returns the kept
    value itself, with the ``retrieved_at`` of the first. No copy is made, so a caller that
    changes the value copies it first, and a function that hands it out says so in its
    docstring. The client neither reads nor fills a keep: an answer read without one is
    parsed again on each hit of the response cache (ADR-0037, decision 5).

    The source states both bounds. A value is dropped once its lifetime, counted from the
    ``retrieved_at`` of its answer, has passed, at the next ``get`` or ``set`` of any key.
    Where the response cache keeps the path too, the source states a ``lifetime`` no shorter
    than the one that ``MemoryCache`` gives the path: a hit of the cache carries the time of
    the first read, so past a shorter lifetime nothing is kept and every call parses again
    until the cache's entry expires. Beside a path that ``MemoryCache`` keeps for the life of
    the process, ``None``, no ``lifetime`` is long enough and every call parses again once the
    keep's has passed, so the source gives such a path a number of seconds in the cache before
    it keeps a parsed value beside it. Beyond ``maxsize`` values the one kept first leaves
    first, and a hit does not change that order. A parsed value has no cheap measure in bytes,
    so the source chooses the count by the size of one value.

    The testing plugin clears every instance before and after each test not marked ``live``
    (ADR-0075, decision 5).

    Args:
        lifetime: Seconds a value is kept, above 0, e.g. ``86400.0`` for a day.
        maxsize: Maximum number of values, 1 or more.

    Attributes:
        lifetime: As given.
        maxsize: As given.

    Raises:
        ValueError: A lifetime that is 0, negative, infinite or NaN, or a ``maxsize`` below 1.
    """

    def __init__(self, *, lifetime: float, maxsize: int) -> None:
        if not (math.isfinite(lifetime) and lifetime > 0):
            raise ValueError(f"lifetime is a number of seconds above 0, not {lifetime!r}")
        if maxsize < 1:
            raise ValueError("maxsize must be at least 1")
        self.lifetime = lifetime
        self.maxsize = maxsize
        self._clock: Callable[[], float] = time.time
        self._answers: dict[Hashable, Answer[T]] = {}
        self._lock = threading.Lock()
        with _KEEPS_LOCK:
            _KEEPS.add(self)

    def get(self, key: Hashable) -> Answer[T] | None:
        """The answer kept under ``key``, itself and no copy, or ``None``.

        Args:
            key: The key that ``set`` was given, e.g. ``(7, "table.csv")``.
        """
        with self._lock:
            self._drop_expired()
            return self._answers.get(key)

    def set(self, key: Hashable, answer: Answer[T]) -> None:
        """Keep ``answer`` under ``key``, in place of an earlier one.

        An answer whose lifetime has passed already is not kept.

        Args:
            key: Names all that the value depends on, e.g. ``(7, "table.csv")`` for a release
                and a file's name.
            answer: The parsed value and when it was retrieved, e.g. ``Answer(rows,
                got.retrieved_at)`` for the rows read from a download.
        """
        with self._lock:
            self._answers.pop(key, None)  # an answer set again is the one kept last
            self._answers[key] = answer
            self._drop_expired()
            if len(self._answers) > self.maxsize:
                del self._answers[next(iter(self._answers))]

    def clear(self) -> None:
        """Drop every value."""
        with self._lock:
            self._answers.clear()

    def _drop_expired(self) -> None:
        """Drop every value whose lifetime has passed; the caller holds the lock."""
        now = self._clock()
        expired = [
            key
            for key, answer in self._answers.items()
            if now > answer.retrieved_at.timestamp() + self.lifetime
        ]
        for key in expired:
            del self._answers[key]
