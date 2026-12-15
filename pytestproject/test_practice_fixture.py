# Level 3 – Parametrization and Markers
# 14. Use @pytest.mark.parametrize to test addition with multiple inputs.
# 15. Parametrize a login test with valid and invalid credentials (using a simple Python function, no API).
# 16. Apply multiple markers to test cases.
# 17. Skip a test using pytest.mark.skip.
# 18. Skip a test conditionally using pytest.mark.skipif.
# 19. Use pytest.mark.xfail for an expected failure.



# Level 4 – Advanced Pytest
# 20. Write a custom Pytest command-line option using pytest_addoption.
# 21. Implement a custom fixture that reads a value from the command line.
# 22. Write a hook to print a message before test execution.
# 23. Execute tests in a specific order.
# 24. Generate an HTML report.
# 25. Run tests in parallel using pytest-xdist.
# 26. Use pytest.raises() to validate exceptions.
# 27. Use monkeypatch to replace a function during testing.
# 28. Write a custom assertion helper.
# 29. Configure test discovery using pytest.ini.
# 30. Write a complete mini Pytest framework with fixtures, parametrization, markers and conftest.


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


