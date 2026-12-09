<p align="center">
  <a href="https://github.com/lupaxa-database-toolbox">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/database-toolbox/readme-logo.png" alt="Database Toolbox" />
  </a>
</p>

<h1 align="center">PostgreSQL Database Size</h1>

PostgreSQL Database Size prints a per-table size report for tables in the `public` schema. Each row shows the table name, an estimated row count, average row length, and total relation size.

Sizes come from `pg_total_relation_size` and are printed with binary units. A total follows the table.

The PyPI name is `lupaxa-postgresql-database-size`. The import path is `lupaxa.postgresql_database_size`. The console script is `postgresql-database-size`.

## Install

```bash
pip install lupaxa-postgresql-database-size
```

Requires Python 3.11 or newer.

## Examples

Print sizes for every table in `public`. `--port` defaults to `5432`.

```bash
postgresql-database-size \
  --username app \
  --password secret \
  --hostname db.example.com \
  --database shop
```

Write the same report to a file:

```bash
postgresql-database-size \
  --username app \
  --password secret \
  --hostname db.example.com \
  --port 5432 \
  --database shop \
  --output sizes.txt
```

A report looks like this:

```text
Table     | Rows | Avg Row Length | Table Size
----------+------+----------------+-----------
customers | 1200 | 128 Bytes      | 1.5 MiB
orders    | 8400 | 256 Bytes      | 12.0 MiB

Total Size: 13.5 MiB
```

Row counts are PostgreSQL's planner estimates (`reltuples`), not an exact `COUNT(*)`. The account needs permission to read those relations. Tables outside `public` are not listed.

<a href="https://github.com/the-lupaxa-project">
  <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer-for-child-orgs.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
