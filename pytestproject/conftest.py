import pytest

@pytest.fixture(params=["chrome", "firefox", "Edge"])
def multipleBrowsers(request):
    '''To parametrize a fixture in pytest, 
    you can either define parameters directly on the fixture using params and request.param
    • Define params: Pass a list of values to @pytest.fixture(params=[...]).
    • Access request.param: Include the built-in request fixture as an argument and 
                            read request.param to get the current value.
    '''
    print("Opening Browser")
    yield
    print("Gracefully closing browser")
    
    return request.param   #return object.params

@pytest.fixture(params=[("chrome","Minal", "pwd@123", "minal322@gmail.com", "female"),
                        ("firefox","abc", "pwd@123", "abc@gmail.com", "male"),
                        ("Edge","dfg", "pwd@123", "tyu@gmail.com", "female")])
def multipleBrowserUserData(request):
    print("This fixture is to test data on multiple browsers")

    yield request.param
    print(f"Gracefully Closing {request.param[0]} browser")
    
   

@pytest.fixture(scope= "class")
def loadData():
    print("Data for User Registration")
    return ["Minal", "pwd@123", "minal322@gmail.com", "female"]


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
