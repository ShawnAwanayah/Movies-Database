"""API connected to the movie database"""
# pylint: disable=unused-variable,too-many-arguments,too-many-positional-arguments
from datetime import datetime
from flask import Flask, request

from database import (
    get_db_connection,
    get_movies,
    get_movie_by_id,
    create_movie,
    delete_movie,
    insert_new_language,
    get_languages
)


app = Flask(__name__)
conn = get_db_connection()


def validate_sort_by(sort_by):
    '''Return if sort query is valid'''
    return sort_by in {'id', 'title', 'score', 'budget', 'revenue'}


def validate_sort_order(order_by):
    '''Return if order query is valid'''
    return order_by in {'asc', 'desc'}


@app.route("/", methods=["GET"])
def endpoint_index():
    return {"message": "Welcome to the Movie API"}, 200


@app.route("/movies", methods=["GET", "POST"])
def endpoint_get_movies():

    if request.method == "GET":
        sort_by = request.args.get("sort_by")
        sort_order = request.args.get("sort_order")
        search = request.args.get("search")
        if sort_by is None and sort_order is None:
            movies = get_movies(conn, sort_by='id', sort_order='asc')
            return movies, 200
        if not validate_sort_by(sort_by):
            return {"error": "Invalid sort_by parameter"}, 400

        if not validate_sort_order(sort_order):
            return {"error": "Invalid sort_order parameter"}, 400

        movies = get_movies(conn, search, sort_by, sort_order)

        if not movies:
            return {"error": "No movies found"}, 404

        return movies, 200

    elif request.method == "POST":
        data = request.json
        title = data["title"]
        release_date = data["release_date"]
        genre = data["genre"]
        overview: str = data.get("overview", "")
        status = data.get("status", "released")
        budget: int = data.get("budget", 0)
        revenue: int = data.get("revenue", 0)
        country: str = data.get("country")
        language: str = data.get("language")
        orig_title: str = data.get("orig_title")

        if not title or not release_date or not genre or not country or not language:
            return {"error": "Missing required fields"}, 400

        try:
            datetime.strptime(release_date, "%m/%d/%Y")
        except ValueError:
            return {"error": "Invalid release_date format. Please use MM/DD/YYYY"}, 400

        try:
            movie = create_movie(conn,
                                 title, release_date, genre, overview, status, budget, revenue, country, language, orig_title)
            return {'success': True, "movie": movie}, 201
        except Exception as e:
            return {"error": str(e)}, 500


@app.route("/movies/<int:movie_id>", methods=["GET", "DELETE"])
def endpoint_get_movie(movie_id: int):
    if request.method == "GET":

        movie = get_movie_by_id(conn, movie_id)

        if not movie:
            return {"error": "Movie not found"}, 404

        return movie, 200

    elif request.method == "DELETE":
        success = delete_movie(conn, movie_id)

        if not success:
            return {"error": "Movie could not be deleted"}, 404

        return {"message": "Movie deleted"}


@app.route('/languages', methods=["GET", "POST",])
def endpoint_get_languages():
    if request.method == "POST":
        data = request.json
        language_name = data['language_name']
        added_language = insert_new_language(conn, language_name)
        return added_language, 201
    return get_languages(conn)


if __name__ == "__main__":
    app.config['TESTING'] = True
    app.config['DEBUG'] = True
    app.run(debug=True, host="0.0.0.0", port=8080)
