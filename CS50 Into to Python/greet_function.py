def greet(name):
    """Return a greeting for name."""
    return f"hello, {name}"

user_name = input("What's your name? ")
message = greet(user_name)
print(message)
