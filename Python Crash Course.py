Hello_world = "Hello, world!"
print(Hello_world)

My_name = "Mohd Rezaie"
print(My_name)

print(F"Hello, {My_name}!.")
My_age = 20

print(f"My name is {My_name}, and I am {My_age} year's old.") 

print(My_name.lower())

print(My_name.upper())

Poet_name = "Moood Rezaie"
Actual_poet = "life is too short not to folow your dreams"

print(F"{Poet_name} once said, {Actual_poet}.!")

my_name = "     Mohd Rezaie    " 
my_name.lstrip()
print(my_name.lstrip())

print(f"my name is {my_name.strip()}\n\t and I am {My_age} years old.")

print(1+2)

fav_number = 69
print(f"my favourite number is {fav_number}.!")

universe_age = 13_800_000_000
print(f"The universe is {universe_age} years old.")

print(1+5)

my_cars = ["Toyota", "Subaru", "Mitsubishi", "BMW", "Mercedes"]
print(my_cars)
print(my_cars[0])
print(my_cars[2].title())
print(my_cars[3].title()) 

print(F"my first car was a {my_cars[0].upper()}.")
my_cars.append("Alfa Romeo")
print(my_cars)

# we will add the 4th car to a lamborghini
my_cars.insert(3, "Lamborghini")
print(my_cars)
del my_cars[3:5]
print(my_cars)

#pop removed the last item in the list and we can store it in a variable 
popped_cars = my_cars.pop()
print(popped_cars)

my_cars.remove("Subaru")
print(my_cars)

My_guests = ["Ali", "Reza", "Sara", "Fatemeh"]
My_guests.remove("Sara")
print(My_guests)
My_guests.append("Mohammad")
My_guests.insert(2, "Nima")
print(My_guests)

Places_to_visit = ["Bali", "Switzerland", "Afghanisatan", "Ice Land", "Mauritious"] 
print(sorted(Places_to_visit))
Places_to_visit.reverse()
print(Places_to_visit)
Places_to_visit.sort(reverse=True)
print(Places_to_visit)
print(Places_to_visit)
Places_to_visit.sort()
print(Places_to_visit)

len(My_guests)

My_guests = ["Ali", "Reza", "Sara", "Fatemeh"]
for guest in My_guests:
    print(F"Hello, {My_guests}. You are invited to my dinner party.")

My_guests = ["Ali", "Reza", "Sara", "Fatemeh"]
for guests in My_guests:
    print(F"Hello, {guests}. You are invited to my dinner party.")


My_cars = ["Toyota", "Nissan", "Mitsubichi", "Land-Cruiser", "Alfa Romeo"]
for car in My_cars:
    print(F"{car}, These are the cars i have ownerd so far!")

My_cars = ["Toyota", "Nissan", "Mitsubichi", "Land-Cruiser", "Alfa Romeo"]
for car in My_cars:
    print(F"{car.title()}, These are the cars i have ownerd so far!")

magicians = ["Ali", "Reza", "Sara", "Fatemeh"]
for magician in magicians:
    print(magician)
    print(F"{magician.title()}, that was a great trick!")

Guests_list = ["Ali", "Reza", "Sara", "Fatemeh"]
for guest in Guests_list:
    print(guest)

magicians = ["Ali", "Reza", "Sara", "Fatemeh"]
for magician in magicians:
    print(f"{magician.title()}, that was a great trick! ")
    print(f"I can't wait to see your next trick.\n")
# f-string tells pything to replace the variable with its value

#forgetting to indent, below is a lodgical error. where the code is valid but the result is not what you expected
magicians = ["Ali", "Reza", "Sara", "Fatemeh"]
for magician in magicians:
    print(f"{magician.title()}, that was a great trick! ")
    print(f"I can't wait to see your next trick {magician.title()}.\n")

# Making numerical lists using the range() function

for value in range(1,5):
    print(value)

# printing even numbers
for value in range(2,11,2):
    print(value)

squares = [] 
for value in range(1,11):
    square = value**2 # two asterisks means power of or exponent
    squares.append(square) 
print(squares)

squares = [value**2 for value in range(1,11)] # this is a list comprehension what allows us to generate the above list of code in one line of code
print(squares)
# simple Statistics with a list of numbers
digits = [1,2,3,4,5,6,7,8,9,0]
print(min(digits))
print(max(digits))
print(sum(digits))
print(len(digits))
print(sum(digits)/len(digits))

# working with part of a list

# slicing a list
players  = ["Charles", "Mohd", "Ali", "Reza", "Sara", "Fatemeh"]
print(players[0:4]) # this will print the first 4 players from index 0 to index 3
print(players[0:4]) # this will print the first 4 players from index 0 to index 3
print(players[:2])# this will print the first 2 players from index 0 to index 1
print(players[2:])# this will print the players from index 2 to index 4
print(players[-3:])# this will print the last 3 players from index -3 to index -1

# copying a list
my_foods = ["Pizza", "Burgers", "Fries"]
friend_foods = my_foods[:] # this will copy the list my_foods to friend_foods
print(f"my favorite foods are: {my_foods}")
print(f"my friend's favorite foods are: {friend_foods}")

my_foods.append("Ice-cream")
friend_foods.append("Salad")
print(f"my favorite foods are: {my_foods}")
print(f"my friend's favorite foods are: {friend_foods}")

# Tuple is a collection which is ordered and unchangeable. In Python tuples are written with round brackets.
dimensions = (200, 50)
print(dimensions[0])

#Looping through all values in a tuple
dimensions = (200, 50)  
for dimension in dimensions:
    print(dimension)


# if statements
cars = ["Toyota", "Nissan", "Mitsubishi", "Land-Cruiser", "Alfa Romeo"]
for car in cars: 
    if car == "Mitsubishi":
        print(car.upper())
    else:
        print(car.lower())

fac_car = ["Porche"] # this is a list with one item
print(fac_car.title()) # this will give an error because title() is a string method not a list method
print(fac_car[0].title()) # this will print the first item in the list and apply the title() method to it

# Checking for inequality
requested_topping = "Mushrooms"
if requested_topping != "Anchovies":
    print("Hold the anchovies!")

# Numberical comparisons

answer = 17
if answer != 42:
    print("That is not the correct answer. Please try again!")

# Mathmethical comparisons
age = 18
if age >= 18:
    print("You are old enough to vote!")
    print("Have you registered to vote yet?")
age >= 65
age == 17
age < 21

#Checking Multiple conditions
age = 12
age_1 = 18
if age >= 18 and age_1 >= 18:
    print("You are old enough to vote!")

#CHecking whether a value is in a list
requested_toppings = ["Mushrooms", "Onions", "Pepperoni"]
'Mushrooms' in requested_toppings

#Checking whether a value is not in a list
banned_users = ["andrew", "carolina", "david"]
user = "marie"
if user not in banned_users:
    print(f"{user.title()}, you can post a response if you wish.")

Full_name = ["Mohd Rezaie"]
name = "Mohd Rezaie"
if name in Full_name:
    print(f"Hello, {name}!. Welcome back.")
car = "subaru"
print("Is car == 'subaru'? I predict True.")    
print(car == 'subaru')

#If Statements 
# If condition_test:
#     do something
name = "Mohd Rezaie"
age = 17
if age >= 18:
    print("You are old enough to vote!")
    print(f"Have you registered to vote yet {name.title()}?")

#If Else Statements
age = 17
if age >= 18:
    print("You are old enough to vote!")
    print("Have you registered to vote yet?")
else:
    print("Sorry, you are too young to vote.")
    print("Please register to vote as soon as you turn 18!")

#the if-elif-else chain
age = 12
if age < 4:
    print("Your admission cost is $2.")
elif age < 18:
    print("Your admission cost is $5.")
else:
    print("Your admission cost is $10.")

# Using multiple elif blocks. Python doesnt require an else block at the end of an if-elif chain.
# You can specify as many elif blocks as you like.
age = 12

if age < 4:
    price = 2
elif age < 18:
    price = 5
elif age < 65:
    price = 10
else:
    price = 5
print(f"Your admission cost is ${price}.")

# Testing multiple conditions

requested_toppings = ["Mushrooms", "Extra cheese"]  
if "Mushrooms" in requested_toppings:
    print("Adding Mushrooms.")  
if "Pepperoni" in requested_toppings:
    print("Adding Pepperoni.")
if "Extra cheese" in requested_toppings:
    print("Adding Extra cheese.")
print("\nFinished making your pizza!")

alien_color = ["green", "yellow", "red"]
if "green" in alien_color:
    print("You just earned 5 points!")
if "yellow" in alien_color:
    print("You just earned 10 points!")
if "red" in alien_color:
    print("You just earned 15 points!")

alien_color = ["green", "yellow", "red"]

if "green" in alien_color:
    print("You just earned 5 points!")
if "yellow" in alien_color:
    print("You just earned 10 points!")
else:
    print("You just earned 15 points!")
# Always check for "green".
# Then check "yellow" and fall back to "else" if "yellow" isn’t there.

# Using if statements with listes
requested_toppings = ["Mushrooms", "Onions", "Pineapple"]
for requested_topping in requested_toppings:
    print(f"Adding {requested_topping}.")
    print("\nFinished making your pizza!") # Becuase this line is indented, it will be executed once for each topping.

requested_toppings = ["Mushrooms", "Onions", "Pineapple"]
for requested_topping in requested_toppings:
    if requested_topping == "Pineapple":
        print("Sorry, we are out of Pineapple right now.")
    else:
        print(f"Adding {requested_topping}.")
print("\nFinished making your pizza!") # Because this line is not indented, it will be executed once after the for loop has finished    

requested_toppings = []
if requested_toppings: # this is how to check if a list is empty or not
    for requested_topping in requested_toppings:
        print(f"Adding {requested_topping}.")
    print("\nFinished making your pizza!") # Because this line is not indented, it will be executed once after the for loop has finished    
else:
    print("Are you sure you want a plain pizza?")

available_toppings = ["Mushrooms", "Olives", "Green Peppers", "Pepperoni", "Pineapple", "Extra cheese"]
requested_toppings = ["Mushrooms", "Fried eggplant", "Extra cheese"]   
for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print(f"Adding {requested_topping}.")
    else:
        print(f"Sorry, we don't have {requested_topping}.")
print("\nFinished making your pizza!") # Because this line is not indented, it will be executed once after the for loop has finished

usernames = ["admin", "mohd", "rezaie", "ali", "sara"]
for username in usernames:
    if username == "admin":
        print("Hello admin, would you like to see a status report?")
    else:
        print(f"Hello {username}, thank you for logging in again.")

usernames = []
if usernames:
    for username in usernames:
        if username == "admin":
            print("Hello admin, would you like to see a status report?")
        else:   
            print(f"Hello {username}, thank you for logging in again.")
else:
        print("We need to find some users!")

current_users = ["mohd", "rezaie", "ali", "sara", "admin"]
new_users = ["Mohd", "Rezaie", "Ali", "Nima", "Sara"]
current_users_lower = [user.lower() for user in current_users] # this will convert all the usernames in current_users to lowercase
for new_user in new_users:
    if new_user.lower() in current_users_lower: # this will check if the new_user is in the current_users list regardless of case sensitivity
        print(f"Sorry {new_user}, that username is already taken. Please enter a new username.")
    else:
        print(f"Great, {new_user} is still available.")
    
# Ordinal Numbers
# Ordinal numbers indicate their position in a list, such as 1st or 2nd.
# Most ordinal numbers end in th, except 1, 2, and 3.   
numbers = list(range(1,10))
for number in numbers:
    if number == 1:
        print("1st")
    elif number == 2:
        print("2nd")
    elif number == 3:
        print("3rd")
    else:
        print(f"{number}th")

#Dictionaries
alien_0 = {"color": "green", "points": 5}       
print(alien_0["color"])
print(alien_0["points"])

alien_0 = {"color": "green", "points": 5}       
new_points = alien_0["points"]  
print(f"You just earned {new_points} points!")

#adding new key-value pairs
alien_0 = {"color": "green", "points": 5}   
print(alien_0)
alien_0["x_position"] = 0
alien_0["y_position"] = 25
print(alien_0)

#Starting with an empty dictionary
alien_0 = {}
alien_0["color"] = "green"
alien_0["points"] = 5   
print(alien_0)

# Modifying values in a dictionary
alien_0 = {"color": "green"}    
print(f"The alien is {alien_0['color']}.")
alien_0["color"] = "yellow"
print(f"The alien is now {alien_0['color']}.")

# Moving the alien to the right
# Determine how far to move the alien based on its current speed.  
alien_0 = {"x_position": 0, "y_position": 25, "speed": "medium"}
print(f"Original position: {alien_0['x_position']}")    
# Move the alien to the right.
# Determine how far to move the alien based on its current speed.
if alien_0["speed"] == "slow":
    x_increment = 1
elif alien_0["speed"] == "medium":
    x_increment = 2
else:
    # This must be a fast alien.
    x_increment = 3
# The new position is the old position plus the increment.
alien_0["x_position"] = alien_0["x_position"] + x_increment 
print(f"New position: {alien_0['x_position']}")