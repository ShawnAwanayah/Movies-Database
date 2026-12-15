import pytest
# pylint: disable=unused-variable,too-many-arguments,too-many-positional-arguments
from api import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
