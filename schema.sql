-- This file contains all of the SQL commands to create the database, tables and relationships for the Movies Database
DROP DATABASE tifd;
CREATE DATABASE tifd;
\c tifd

CREATE TABLE country (
    id INT GENERATED ALWAYS AS IDENTITY,
    country_name VARCHAR(255),
    PRIMARY KEY (id)
);

CREATE TABLE language (
    id INT GENERATED ALWAYS AS IDENTITY,
    language_name VARCHAR(255),
    PRIMARY KEY (id)
);

CREATE TABLE movie (
    id INT GENERATED ALWAYS AS IDENTITY,
    title VARCHAR(255),
    release_date DATE,
    score FLOAT,
    overview TEXT,
    orig_title VARCHAR(255),
    movie_status VARCHAR(255),
    language_id INT,
    budget FLOAT,
    revenue FLOAT,
    country_id INT,
    PRIMARY KEY (id),
    FOREIGN KEY (country_id) REFERENCES country(id) ON DELETE CASCADE,
    FOREIGN KEY (language_id) REFERENCES language(id) ON DELETE CASCADE
);

CREATE TABLE genre (
    id INT GENERATED ALWAYS AS IDENTITY,
    genre_name VARCHAR(255),
    PRIMARY KEY (id)
);
 
CREATE TABLE movie_genres (
    id INT GENERATED ALWAYS AS IDENTITY,
    movie_id INT,
    genre_id INT,
    PRIMARY KEY (id),
    FOREIGN KEY (movie_id) REFERENCES movie(id) ON DELETE CASCADE,
    FOREIGN KEY (genre_id) REFERENCES genre(id) ON DELETE CASCADE
);