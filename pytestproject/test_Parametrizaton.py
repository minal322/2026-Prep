import pytest

def test_multipleBrows(multipleBrowsers):
    '''this will get all browsers and execute one by one '''
    print(f"Login is successfull {multipleBrowsers}")


def test_mulBrowsUsersData(multipleBrowserUserData):
    print(f"Browser is {multipleBrowserUserData[0]}")
    print("UserName: ", {multipleBrowserUserData[1]})
    print(f"Password : {multipleBrowserUserData[2]}")
    print(f"Email: {multipleBrowserUserData[3]}")
    print(f"Gender: {multipleBrowserUserData[4]}")


@pytest.mark.parametrize("a,b,result",[(1,2,3),(4,5,7),(5,0,5)])
def test_add(a,b ,result):
    '''Parameterized test using multiple data set to a test'''
    assert a+b == result
