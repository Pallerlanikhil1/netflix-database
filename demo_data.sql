-- Synthetic rows for a quick local demo. Run only in a fresh demo database.
USE shows_movies;

START TRANSACTION;
INSERT INTO titles
    (id, title, type, release_year, runtime, age_certification, seasons,
     genres, production_countries, imdb_score, tmdb_score, tmdb_popularity)
VALUES
    ('demo-m1', 'Harbor Lights', 'MOVIE', 2018, 104, 'PG', NULL, 'Drama', 'US', 8.4, 8.2, 92),
    ('demo-m2', 'Paper Satellites', 'MOVIE', 2021, 95, 'PG', NULL, 'Comedy', 'GB', 6.3, 6.8, 41),
    ('demo-s1', 'Northbound', 'SHOW', 2022, 48, 'TV-14', 3, 'Drama', 'CA', 8.7, 8.5, 78),
    ('demo-s2', 'City Almanac', 'SHOW', 2016, 25, 'TV-PG', 2, 'Comedy', 'US', NULL, 6.4, 34);

INSERT INTO credits (id, name, `character`, role)
VALUES
    ('demo-m1', 'Avery Park', 'Morgan', 'ACTOR'),
    ('demo-m1', 'Jordan Lee', NULL, 'DIRECTOR'),
    ('demo-m2', 'Jordan Lee', NULL, 'DIRECTOR'),
    ('demo-s1', 'Avery Park', 'Morgan', 'ACTOR');
COMMIT;
