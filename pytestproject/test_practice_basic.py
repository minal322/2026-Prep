import pytest

# 1. Write a simple Pytest test case to verify addition of two numbers.

def test_add():
    a =10
    b=20
    assert a+b == 30

@pytest.mark.parametrize("num1, num2",[(10,20),(30,56)])
def test_add2(num1,num2):
    print(num1+num2)



# 2. Write multiple test cases using Pytest.
def test_mul1():
    print("Test 1")

def test_mul2():
    print("test 1")

# 3. Write a test case to verify a string is palindrome.

@pytest.mark.parametrize("str",["abba","dfghj","dioid"])
def test_palindrome(str):
    assert str == str[::-1]

# 4. Write a test case to check whether a number is even or odd.
def test_evenodd():
    num = 387879865
    if(num % 2 == 0):
        print("even number")
    else:
        print("odd number")


# 5. Write a test case using multiple assertions.
def test_letsassert():
    assert 1+2 == 3
    assert 5-4 == 2

# 6. Write a test case that intentionally fails and understand the failure report.


@pytest.mark.xfail
def test_letsfail():
    print("Failing this test intentionally")