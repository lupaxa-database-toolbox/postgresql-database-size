"""Calculate PostgreSQL table sizes."""

from __future__ import annotations

import sys

import psycopg
from humanize import naturalsize

from lupaxa.postgresql_database_size.sizing import compute_avg_row_length
from lupaxa.postgresql_database_size.text_table import format_text_table

_LIST_TABLES_QUERY = """
SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' ORDER BY table_name
"""

_SIZE_QUERY = """
SELECT pg_total_relation_size(%s::regclass), pg_table_size(%s::regclass), reltuples
FROM pg_class
WHERE relname = %s
"""


class DatabaseSizeCalculator:
    """Connect to PostgreSQL and report table sizes."""

    def __init__(
        self,
        *,
        username: str,
        password: str,
        database: str,
        hostname: str,
        port: int = 5432,
        output: str | None = None,
    ) -> None:
        self._dbname = database
        self._user = username
        self._password = password
        self._host = hostname
        self._port = port
        self._output_path = output

    def _connect(self) -> psycopg.Connection:
        try:
            return psycopg.connect(
                dbname=self._dbname,
                user=self._user,
                password=self._password,
                host=self._host,
                port=self._port,
            )
        except psycopg.Error as err:
            print(f"Error: {err}", file=sys.stderr)
            raise SystemExit(1) from err

    def _get_tables(self, cursor: psycopg.Cursor) -> list[str]:
        cursor.execute(_LIST_TABLES_QUERY)
        return [row[0] for row in cursor.fetchall()]

    def _calculate_table_sizes(self, cursor: psycopg.Cursor, tables: list[str]) -> tuple[str, str]:
        total_size = 0
        rows: list[list[object]] = []
        for table in tables:
            cursor.execute(_SIZE_QUERY, (table, table, table))
            result = cursor.fetchone()
            if result is None:
                continue
            table_total_size = int(result[0])
            table_data_size = int(result[1])
            reltuples = float(result[2])
            avg_row_length = compute_avg_row_length(table_data_size, reltuples)
            total_size += table_total_size
            rows.append([table, int(reltuples), naturalsize(avg_row_length, binary=True), naturalsize(table_total_size, binary=True)])
        table_text = format_text_table(["Table", "Rows", "Avg Row Length", "Table Size"], rows)
        return table_text, naturalsize(total_size, binary=True)

    def display_size_details(self) -> None:
        """Print or write table size details."""
        connection = self._connect()
        try:
            with connection.cursor() as cursor:
                tables = self._get_tables(cursor)
                table_text, total_size_str = self._calculate_table_sizes(cursor, tables)
                if self._output_path:
                    with open(self._output_path, "w", encoding="utf-8") as outfile:
                        outfile.write(table_text)
                        outfile.write(f"\n\nTotal Size: {total_size_str}\n")
                else:
                    print(table_text)
                    print(f"\nTotal Size: {total_size_str}")
        finally:
            connection.close()
