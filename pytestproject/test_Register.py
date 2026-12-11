import pytest

@pytest.mark.usefixtures("loadData")
class TestRegister:
    def test_register_user(self,loadData):
        #print("Get Data from Fixture", loadData)
        print("UserName: ", loadData[0])
        print(f"Password : {loadData[1]}")
        print(f"Email: {loadData[2]}")
        print(f"Gender: {loadData[3]}")