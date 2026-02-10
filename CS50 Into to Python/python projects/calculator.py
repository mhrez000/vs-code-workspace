# This program make a simple calculator that can add, subtract, multiply and divide using fuctions

# Define functions for each operation
def add(x,y):
    #This function adds two numbers
    return x + y

def subtract (x,y):
    #This function subtracts two numbers
    return x - y

def multiply (x,y):
    #This funcion multiplies two numbers
    return x * y

def divide (x,y):
    #This function divides two numbers
    return x / y

# Take input from the user
print("select operation.")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")

choice = input("Enter choice (1/2/3/4): ")


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if choice == '1':
    print("Result:", add(num1, num2))
elif choice == '2':
    print("Result:", subtract(num1, num2))
elif choice == '3':
    print("Result:", multiply(num1, num2))
elif choice == '4':
    print("Result:", divide(num1, num2))
else:
    print("Invalid input")