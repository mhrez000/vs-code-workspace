# x = int(input("what is x?"))  # integer variable
# y = int(input("what is y?"))  # integer variable
""" 
Control flow example
if x < y:
    print("x is less than y")
elif x > y:
    print("x is greater than y")
else:
    print("x is equal to y")
"""
"""
 Elimination of redundant checks
if x != y:
    print("x is not equal to y")
else:
    print("x is equal to y")
    """
"""
# Modelo operator  and checking parity
x = int(input("what is x?")) 
if x % 2 == 0:
    print("x is even")
else:
    print("x is odd")
"""
"""
# Using the above example in a fuction
def is_even(n):
    return n % 2 == 0

def main():
    x = int(input("what is x?")) 
    if is_even(x):
        print("x is even")
    else:
        print("x is odd")
main()"""

"""# Match statement
name = input("What is your name? ")
match name:
    case "Harry":
        print("Gryffindor!")
    case "Hermione":
        print("Gryffindor!")
    case "Ron":
        print("Gryffindor!")
    case "Draco":
        print("Slytherin!")
    case _:
        print("Who?") """       

# 3 levels of Modulo operator 
# Easy example
"""
n = int(input("Enter a number: "))
if n % 2 == 0:
     print("Even")  
else:
    print("Odd")"""

# Intermediate example
"""
n = int(input("Enter a number: "))
if n ==0:
    print("Zero is even, but neither positove nor negative")
elif n > 0:
    if n % 2 == 0:
        print("Positive even number")
    else:
        print("Positive odd number")
else:
    if n % 2 == 0:
        print("Negative even number")
    else:
        print("Negative odd number")"""

# Advanced example
def is_prime(n):
    if n <= 1:
        return False
    if n ==2:
         return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def main():
    count = 0
    primes = 0
    non_primes = 0
    while true:
        s = input("Enter a number(pr 'q' to quit):" )
        if s.lower() in ("q", "quit"):
            break
        try:
            n = int(s)  
        except ValueError:
            print("Invalid input. Please enter an integer or 'q' to quit.")
            continue
        count += 1
        if n % 2 == 0:
            parity = "even"
        else:
            parity = "odd"
        if is_prime(n):
            primes += 1
            print(f"{n} is a {parity} prime number.")
        else:
            non_primes += 1
            print(f"{n} is a {parity} non-prime number.")
    print(f"processed {count} numbers: {primes} primes and {non_primes} non-primes. 

if __name__== "__main__":
    main()
