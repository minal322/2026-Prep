import pytest

@pytest.fixture(scope="class")
def dbconn():
    print("Opening a Database connection")

    yield
    print("closing a database connection")


@pytest.fixture
def setup():
    print("Before FIXTURE")

    yield
    print("Teardown")
