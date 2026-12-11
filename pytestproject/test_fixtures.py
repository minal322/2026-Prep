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


def test_fourth(setup,dbconn):
    '''Two fixtured are passed as an argument to this test both fixture will execute first setup 2nd dbconn'''
    print("Fourth test")



def test_fourth(setup,dbconn):
    '''No fixture is passed as argument so fixture will not run for this test teardown as well'''
    print("Fifth test")