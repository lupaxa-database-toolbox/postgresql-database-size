"""PostgreSQL table size reporting for the Database Toolbox."""

from __future__ import annotations

from lupaxa.postgresql_database_size.calculator import DatabaseSizeCalculator
from lupaxa.postgresql_database_size.sizing import compute_avg_row_length
from lupaxa.postgresql_database_size.version import __version__, get_version

__all__ = ["DatabaseSizeCalculator", "__version__", "compute_avg_row_length", "get_version"]
