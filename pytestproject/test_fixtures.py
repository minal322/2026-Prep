import pytest


@pytest.fixture
def setup():
    print("Before FIXTURE")

    yield
    print("Teardown")


@pytest.fixture
def dbconn():
    print("Opening a Database connection")

    yield
    print("closing a database connection")

def test_dummy(setup):
    '''Passed Fixture as an arguemnt to test '''
    print("Inside dummy test for fixtures")

def test_second(dbconn):
    '''another fixture is passed to this specific test'''
    print("Second test")

def test_third(setup):
    print("Third test")


def test_fourth():
    '''No fixture is passed as argument so fixture will not run for this test teardown as well'''
    print("Fourth test")