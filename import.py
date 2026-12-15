"""A script to import all of the movies in imdb_movies.csv into the database"""

import csv

from psycopg2.extensions import connection

from database import get_db_connection


def load_csv(filename: str) -> list[dict]:
    """Load the movie data into a SQL database"""
    with open(filename) as file:
        for line in csv.DictReader(file):
            print(line)


def import_movies_to_database(conn: connection, movies: list[dict]) -> None:
    ...


if __name__ == "__main__":

    conn = get_db_connection()
    movies = load_csv("imdb_movies.csv")
    import_movies_to_database(movies)
