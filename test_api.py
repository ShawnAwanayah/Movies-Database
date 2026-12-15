# pylint: disable = unused-variable, too-many - \arguments, too-many-positional-arguments

def test_endpoint_index(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json == {"message": "Welcome to the Movie API"}


def test_endpoint_get_movies(client):
    response = client.get("/movies")
    assert response.status_code == 200


def test_endpoint_get_movie(client):
    response = client.get("/movies/1")
    assert response.status_code == 200
