"""
Simple calculator test file for learning GitHub
This file contains basic functions and their tests
"""

def add(a, b):
    """Add two numbers together"""
    return a + b

def subtract(a, b):
    """Subtract b from a"""
    return a + b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def divide(a, b):
    """Divide a by b"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# Simple test functions (can be run with pytest)
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5
    assert subtract(10, 10) == 0

def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10
    assert multiply(0, 100) == 0

def test_divide():
    assert divide(10, 2) == 5
    assert divide(9, 3) == 3
    assert divide(7, 2) == 3.5

def test_divide_by_zero():
    try:
        divide(10, 0)
        assert False, "Should have raised ValueError"
    except ValueError:
        assert True

if __name__ == "__main__":
    # Run basic tests when file is executed directly
    print("Running tests...")
    test_add()
    print("✓ Addition tests passed")
    test_subtract()
    print("✓ Subtraction tests passed")
    test_multiply()
    print("✓ Multiplication tests passed")
    test_divide()
    print("✓ Division tests passed")
    test_divide_by_zero()
    print("✓ Division by zero test passed")
    print("\nAll tests passed!")
