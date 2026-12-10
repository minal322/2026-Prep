import time
import pytest


@pytest.mark.smoke
def test_firsttest():
    print("this is my Marker test as smoke ")



@pytest.mark.smoke
def test_deffffff():
    print("this is my Marker test as smoke ")


@pytest.mark.slow
def test_deffff():
    '''pytest -m "not slow" -v ------ marked this test as slow and
      this command will not execute this test and run all remaining tests
      
      pytest -m "slow" -v
      pytest -m slow -v  ----- will only execute test which has mark as slow 
      
      '''
    # time.sleep(30)
    print("this is my Marker test as smoke ")


@pytest.mark.xfail
def test_name():
    '''To not show specific test in report or output --- Test will run but marked as xpasssed '''
    name = "Minal"
    assert name == "Minal" , "Names are diffrent , test Failed"

@pytest.mark.skip
def test_secondtest():
   # time.sleep(30)
    print("this is my second pytest ")


def test_seeeee():
   # time.sleep(30)
    print("this is my second pytest ")

def test_eeeeeest():
   # time.sleep(30)
    print("this is my second pytest ")