import pytest

@pytest.mark.usefixtures("dbconn")
class TestEmp:
    def test_dummy(self):
      '''Passed Fixture as an arguemnt to test '''
      print("Inside dummy test for fixtures")

    def test_second(self):
        '''another fixture is passed to this specific test'''
        print("Second test")

    def test_third(self):
        print("Third test")

    def test_fourth(self):
        '''Two fixtured are passed as an argument to this test both fixture will execute first setup 2nd dbconn'''
        print("Fourth test")

    def test_fifth(self):
        '''No fixture is passed as argument so fixture will not run for this test teardown as well'''
        print("Fifth test")