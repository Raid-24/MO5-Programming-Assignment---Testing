# Raidan George
# MO5 Programming Assignment - Testing.py
#This script contains a test case, assertion, and entry point for testing the sum function.

def test_sum():
    assert sum([1, 2, 3]) == 6, "Should be 6"

if __name__ == "__main__":
    test_sum()
    print("Everything passed")