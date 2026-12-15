"""Functions used for the backend of api.py"""
# pylint: disable=unused-variable,too-many-arguments,too-many-positional-arguments

from typing import Any
from psycopg2 import connect
from psycopg2.extras import RealDictCursor
from psycopg2.extensions import connection
from datetime import date


def get_db_connection() -> connection:
    """Returns a live connection from the database."""
    return connect(dbname='tifd', cursor_factory=RealDictCursor)


def get_movie_by_id(conn: connection, movie_id: int) -> dict[str, Any]:
    """Returns details of a single movie based on ID."""

    with conn.cursor() as cursor:
        query = """
        SELECT *
        FROM movie
        WHERE id = %(movie_id)s;
        """

        cursor.execute(query, {'movie_id': movie_id})
        rows = cursor.fetchone()
    return rows


def get_languages(conn: connection) -> dict[str, Any]:
    """Returns all languages."""

    with conn.cursor() as cursor:
        query = """
        SELECT *
        FROM language;
        """

        cursor.execute(query)
        rows = cursor.fetchall()
    return rows


def insert_new_language(conn: connection, language_name: str) -> int:
    """Inserts a new language into the database, returning its ID."""
    with conn.cursor() as cursor:
        language_query = """
        INSERT INTO language (language_name) VALUES (%(language_name)s);
        SELECT id
        FROM language
        WHERE language_name = %(language_name)s;
        """
        cursor.execute(language_query, {'language_name': language_name})
        conn.commit()
        row = cursor.fetchall()

    return row


def get_movies(conn: connection, search: str = None,
               sort_by: str = None, sort_order: str = None) -> list[dict]:
    """Returns a list of movies from the database."""
    with conn.cursor() as cursor:
        query = """
        SELECT *
        FROM movie
        """

        if search is not None:
            query += f" WHERE title ILIKE '%{search}%'"
        if sort_by is not None and sort_order is not None:
            query += f' ORDER BY {sort_by} {sort_order}'

        query += ";"

        cursor.execute(query)
        conn.commit()
        rows = cursor.fetchall()
        return rows


def create_movie(conn: connection, title: str, release_date: date,
                 genre: str, overview: str, status: str, budget: int,
                 revenue: int, country: str, language: str, orig_title) -> dict:
    """Adds a new movie to the database, returning the full row's data."""

    with conn.cursor() as cursor:
        movie_query = """
        INSERT INTO movie (
            title,
            release_date,
            overview,
            movie_status,
            budget,
            revenue,
            country_id,
            language_id,
            orig_title
            ) 
        VALUES (
            %(title)s,
            %(release_date)s,
            %(overview)s,
            %(status)s,
            %(budget)s,
            %(revenue)s,
            (SELECT id FROM country WHERE country_name = %(country)s),
            (SELECT id FROM language WHERE language_name = %(language)s),
            %(orig_title)s
        )
        RETURNING *;
        """
        genre_query = """    
        INSERT INTO movie_genres (movie_id, genre_id)
        VALUES (%(movie_id)s, (SELECT id FROM genre WHERE genre_name = %(genre)s));
        """
        movie_params = {"title": title, "release_date": release_date, "overview": overview,
                        "orig_title": orig_title, "status": status, "budget": budget,
                        "revenue": revenue, "language": language, "country": country,
                        "genre": genre}
        cursor.execute(movie_query, movie_params)
        movie = cursor.fetchone()

        cursor.execute(genre_query, {"movie_id": movie['id'], "genre": genre})
        conn.commit()
        return movie


def delete_movie(conn: connection, movie_id: int) -> dict:
    """Removes a movie from the database, returning the full row's data."""
    with conn.cursor() as cursor:

        movie_query = """
        DELETE FROM movie
        WHERE id = %(movie_id)s
        """
        params = {"movie_id": movie_id}
        cursor.execute(movie_query, params)
        conn.commit()
        return True
