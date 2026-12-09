"""Table size calculation helpers."""

from __future__ import annotations

from lupaxa.postgresql_database_size.sizing import compute_avg_row_length


def test_compute_avg_row_length_divides_when_rows_present() -> None:
    assert compute_avg_row_length(1000, 10.0) == 100


def test_compute_avg_row_length_returns_zero_without_rows() -> None:
    assert compute_avg_row_length(1000, 0.0) == 0
