"""Run the catalog reports locally using only Python 3.10+ and SQLite."""

import argparse
import math
from pathlib import Path
import sqlite3
from contextlib import closing

ROOT = Path(__file__).resolve().parent


def demo_database():
    db = sqlite3.connect(":memory:")
    db.create_function("floor", 1, math.floor)
    db.create_function("concat", -1, lambda *args: "".join(map(str, args)))
    db.executescript("""
        PRAGMA foreign_keys = ON;
        ATTACH DATABASE ':memory:' AS shows_movies;
        CREATE TABLE shows_movies.titles (
            id TEXT PRIMARY KEY, title TEXT NOT NULL, type TEXT NOT NULL,
            release_year INTEGER, runtime INTEGER, age_certification TEXT,
            seasons INTEGER, genres TEXT, production_countries TEXT,
            imdb_score REAL, tmdb_score REAL, tmdb_popularity REAL
        );
        CREATE TABLE shows_movies.credits (
            id TEXT NOT NULL REFERENCES titles(id), name TEXT NOT NULL,
            character TEXT, role TEXT NOT NULL
        );
    """)
    data = (ROOT / "demo_data.sql").read_text(encoding="utf-8")
    db.executescript(data.replace("USE shows_movies;", "").replace("START TRANSACTION;", "BEGIN;"))
    return db


def reports():
    """Read the project's single-statement reports with their comment headings."""
    statement = ""
    heading = ""
    for line in (ROOT / "Netflix_SQL_Analysis.sql").read_text(encoding="utf-8").splitlines():
        if not statement and line.startswith("--"):
            heading = line[2:].strip()
        elif statement or line.strip():
            statement += line + "\n"
            if sqlite3.complete_statement(statement):
                yield heading, statement
                heading = statement = ""
    if statement.strip():
        raise ValueError(f"Incomplete SQL in {heading}")


def main():
    queries = list(reports())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=int, choices=range(1, len(queries) + 1))
    parser.add_argument("--list", action="store_true", help="list report numbers")
    args = parser.parse_args()
    with closing(demo_database()) as db:
        for number, (heading, query) in enumerate(queries, 1):
            if args.report and args.report != number:
                continue
            print(f"{number}. {heading}")
            if args.list:
                continue
            result = db.execute(query)
            print(" | ".join(col[0] for col in result.description))
            for row in result:
                print(" | ".join("NULL" if v is None else str(v) for v in row))
            print()


if __name__ == "__main__":
    main()
