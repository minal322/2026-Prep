# Level 3 – Parametrization and Markers

import pytest
# 14. Use @pytest.mark.parametrize to test addition with multiple inputs.
@pytest.mark.parametrize("a,b,result" , [(10,20,30),(40,20,30),(150,20,180),(10,80,90),(10,20,30)])
def test_addition(a,b,result):
    assert a+b == result

# 15. Parametrize a login test with valid and invalid credentials (using a simple Python function, no API).
def loginvalid(uname,pwd):
    u = "minal"
    p = "minal@123"
    if(uname == u and pwd == p):
        return "valid"
    else:
        return "invalid"


@pytest.mark.params
@pytest.mark.parametrize("username,password,result",[
        ("minal", "minal@123", "valid"),           # Valid credentials
        ("difgj", "pass", "invalid"),           # Invalid username and password
        ("minal", "wrongpass", "valid"),      # Valid username, wrong password
        ("", "minal@123", "invalid"),           # Empty username
        ("minal", "", "invalid"),               # Empty password
        ("", "", "invalid"),                    # Both fields empty
        ("admin' OR '1'='1", "pass", "valid") # SQL injection attempt
       ])
def test_login(username,password,result):
    assert loginvalid(username,password) == result

# 16. Apply multiple markers to test cases.
@pytest.mark.smoke
@pytest.mark.sanity
def test_multiplemarkers():
    print("this test is of multiple markers")

# 17. Skip a test using pytest.mark.skip.
@pytest.mark.skip
def test_skipped():
    print("Just skipping this test ")

# 18. Skip a test conditionally using pytest.mark.skipif.
@pytest.mark.skipif(10==10,reason="given values are same")
def test_skipcondition():
    assert 10 == 20


# 19. Use pytest.mark.xfail for an expected failure.
@pytest.mark.xfail
def test_makexfail():
    assert "passed" == "passed"
