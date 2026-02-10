#print(*objects, sep=' ', end='\n', file=None, flush=False)
print("hello, world")

print("Hello line 1")
print("Hello line 2")
#Output:
#Hello line 1
#Hello line 2
print("Hello line 3", end=" ")
print("Hello line 4")
#output:
# Hello line 3 Hello line 4

print('Enter your name:')
x = input()
print('Hello, ' + x)#greet the user by name

with open("output.txt", "w") as f:
    print("This will be written to a file.", file=f)
# This will create a file named output.txt with the specified text inside.

# Printing single or Multiple values
print("Hello", "world", sep=", ")

#multiple values
First_name = "Mohd"
Last_name = "Rezaie"
age = 25
print(First_name, Last_name, age, sep=" | ") #Output: Mohd | Rezaie | 25
print(F" my first name is {First_name}, and last name is {Last_name}, and i am  {age} years old.") # Output: my first name is Mohd, and last name is Rezaie, and i am  25 years old.

#using the end argument
import time
for i in range(5):
    print(i, end=" ", flush=True) # flush=True ensures that the output is printed immediately end="" prevents new line after each print. great for progress indicators. or lists in the same line
    time.sleep(0.1)
print("Done!") # Output: 0 1 2 3 4 Done!

print("Loading", end="......")
print("Complete!") # Output: Loading......Complete!

#Formatting Numbers (e.g., controlling decimal places):
pi = 3.141592653589793
print(f"Pi rounded to 2 decimal places: {pi:.2f}")  # Output: Pi rounded to 2 decimal places: 3.14

#Using the file argument to redirect output to a file:
data = [1, 2, 3, 4, 5]
with open("data.txt", "w") as file: # The output is written to 'log.txt' instead of the console
    print(*data, file=file)  # This will write "1 2 3 4 5" to data.txt

data = [1, 2, 3, 4]

# Open a file in write mode ('w')
with open('log.txt', 'w') as f:
    # The output is written to 'log.txt' instead of the console
    print("Data processing started.", file=f) # This will write "Data processing started." to log.txt
    print("Processed list:", data, file=f) # This will write "Processed list: 1 2 3 4" to log.txt





                                    ##### Using Input Function #####
name = input("What is your name?") #prompt the user for their name and store it in the variable 'name'
print(f"Hello, {name}!") #greet the user using their name

year_input = input("Enter the current year: ") 
print(f"Type of year_input: {type(year_input)}") # Output: Type of year_input: <class 'str'>

#Handling Multiple Inputs
names_string = input("Enter three names separated by a space: ")
# User types: Alice Bob Charlie

name_list = names_string.split() # Split the input string into a list of names
print(name_list)
# Output: ['Alice', 'Bob', 'Charlie']

#Getting multuple numbers
numbers_string = input("Enter three number seperated by a comma:")
# User types: 10,20,30
data_points = [int(num) for num in numbers_string.split(",")]
print(data_points)
print(f"sum: { sum(data_points)} average: { sum(data_points)/len(data_points)}")



