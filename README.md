# Netflix Catalog Analysis

Explore a streaming catalog in MySQL through IMDb and TMDB scores, release years, runtimes, certifications, and cast and director credits. The Tableau dashboard is included as a screenshot.

![Tableau dashboard preview](Netflix%20Dashboard%20%28Tableau%29.png)

## Try all 22 reports with Python

From the repository root, use Python 3.10 or later. The demo uses the standard
library and builds a temporary SQLite database in memory on every run.

```sh
python catalog_demo.py --list
python catalog_demo.py --report 14
python catalog_demo.py
python -m unittest -v
```

Report 14 should return Northbound (3 seasons) followed by City Almanac (2).
Try changing the season counts in a local copy of `demo_data.sql` and run it
again. The reports use title IDs so two shows with the same name stay separate.
Actor rankings count each title once per performer name, even when the performer
plays several characters. People who share a name cannot be distinguished.

Both demos read the same fictional records and analysis queries. SQLite uses
a simplified schema and Python functions for FLOOR and CONCAT. MySQL can
produce different rounding and text comparisons. Use MySQL to check schema
constraints and results for your own dataset.

[How to contribute a query or report a bug](CONTRIBUTING.md)

## Run the MySQL demo

With MySQL installed and an account that can create a database, run the following from the repository root. Replace `YOUR_MYSQL_USER` with your local MySQL username.

```sh
mysql -u YOUR_MYSQL_USER -p < schema.sql
mysql -u YOUR_MYSQL_USER -p < demo_data.sql
mysql -u YOUR_MYSQL_USER -p < Netflix_SQL_Analysis.sql
```

The commands use input redirection. In PowerShell, open the MySQL client with `mysql -u YOUR_MYSQL_USER -p` and enter `source schema.sql`, `source demo_data.sql`, and `source Netflix_SQL_Analysis.sql` on separate lines.

Load the demo once into a fresh database. Its records are fictional. The top-rated movie and show should be **Harbor Lights** (8.40) and **Northbound** (8.70). **City Almanac** has no IMDb score and should be absent from both show rankings.

## Use your own dataset

Load titles first and credits second, matching the columns in [schema.sql](schema.sql). Keep missing numeric values as SQL `NULL`, use `MOVIE` and `SHOW` for title type, and keep each credit's `id` tied to a title. Genre and country queries group by the stored field value, so a multi-value entry counts as a combination.
