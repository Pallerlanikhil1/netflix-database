# Netflix Catalog Analysis

Explore a streaming catalog in MySQL through IMDb and TMDB scores, release years, runtimes, certifications, and cast and director credits. The Tableau dashboard is included as a screenshot.

![Tableau dashboard preview](Netflix%20Dashboard%20%28Tableau%29.png)

## Run the demo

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
