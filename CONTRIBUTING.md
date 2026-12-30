# Contributing to the catalog reports

Run `python catalog_demo.py --list` to find a report. For a bug, include its name,
the database engine and version, a minimal fictional input, and the expected
and actual rows. Keep credentials and proprietary data out of issues.

For a new query, start with a single line beginning with `--` that describes
the question. End the query with a semicolon. Explain what one row represents
and how you handle missing values and ties. Use the title ID for identity.

Add a regression case in `test_catalog.py` and run `python -m unittest -v`.
If you change the schema, update the SQLite example in `catalog_demo.py` too.
Check the MySQL commands in the README against a fresh local demo database.
In your pull request, list the engines you tested and mention any differences.
