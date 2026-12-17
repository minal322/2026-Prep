# Level 2 – Fixtures
# 7. Create a fixture to initialize a browser-like resource before a test.
import pytest


@pytest.fixture
def assignResource():
    listofbrow = ["chrome", "edge", "firefox"]

    yield listofbrow

def test_resouce(assignResource,):
    print("Resource is ", assignResource)

# 8. Write a fixture with scope="module".

@pytest.fixture(scope="module")
def modulefix():
    print("this fixture scope is module")


# 9. Write a fixture using yield for setup and teardown.
@pytest.fixture
def setupteam():
    print("this is setup")

    yield
    print("this is teardown")


def test_check(setupteam,modulefix):
    assert "hello" is "hello"


# 10. Create two fixtures and use them in one test.

@pytest.fixture
def hello():
    print("this is one fixture")

@pytest.fixture
def hello2():
    print("this is second fixture")

def testTwo(hello,hello2):
    print("Called both Fixtures")

# 11. Create an autouse fixture.


# 12. Create a fixture in conftest.py and use it in another test file.


# 13. Write a fixture that accepts parameters.

@pytest.fixture(params=["chrome","edge","ie"])
def paramsss(request):
    print("this is paramertrized fixture")
    yield request.param


def test_fetch(paramsss):
    print(paramsss)


