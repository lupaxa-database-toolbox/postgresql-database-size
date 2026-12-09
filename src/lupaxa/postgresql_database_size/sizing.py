"""Pure helpers for table size calculations."""

from __future__ import annotations


def compute_avg_row_length(table_size: int, reltuples: float) -> int:
    """Return average row length in bytes, or zero when row count is unknown."""
    if reltuples <= 0:
        return 0
    return int(table_size // reltuples)
