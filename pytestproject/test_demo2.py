import time
import pytest
def test_firsttest(setup):
    print("Hello ")

@pytest.mark.skip
def test_adddition():
    name = "Minal"
    assert 4+2 == 6, "Addition result is not correct, Test Failed" 

