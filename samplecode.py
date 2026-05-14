def greet(name):
    """
    Greets the user with the provided name.
    """
    print(f"Hello, {name}! Welcome to the sample code.")

def add(a, b):
    """
    Returns the sum of two numbers.
    """
    return a + b

if __name__ == "__main__":
    greet("Alice")
    result = add(5, 7)
    print(f"The sum of 5 and 7 is {result}.")