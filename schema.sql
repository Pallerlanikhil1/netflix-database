CREATE DATABASE IF NOT EXISTS shows_movies CHARACTER SET utf8mb4;
USE shows_movies;

CREATE TABLE IF NOT EXISTS titles (
    id VARCHAR(32) PRIMARY KEY,
    title VARCHAR(512) NOT NULL,
    type ENUM('MOVIE', 'SHOW') NOT NULL,
    release_year SMALLINT UNSIGNED,
    runtime SMALLINT UNSIGNED,
    age_certification VARCHAR(32),
    seasons SMALLINT UNSIGNED,
    genres TEXT,
    production_countries VARCHAR(512),
    imdb_score DECIMAL(5, 2),
    tmdb_score DECIMAL(5, 2),
    tmdb_popularity DECIMAL(12, 4)
);

CREATE TABLE IF NOT EXISTS credits (
    id VARCHAR(32) NOT NULL,
    name VARCHAR(255) NOT NULL,
    `character` VARCHAR(512),
    role VARCHAR(32) NOT NULL,
    INDEX credits_title_id (id),
    FOREIGN KEY (id) REFERENCES titles (id)
);
