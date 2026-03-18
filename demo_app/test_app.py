from app import greet, parting

def test_greet():
    assert greet("Greg") == "Hello, Greg!", f"Unexpected: {greet('Greg')}"
    print("test_greet PASSED")

def test_parting():
    assert parting("Greg") == "Goodbye, Greg!", f"Unexpected: {parting('Greg')}"
    print("test_parting PASSED")

if __name__ == "__main__":
    test_greet()
    test_parting()
    print("All tests passed.")
