#The membership check operator, (in) is one of the most pythonic and readable ways to test if a value exists within a sequence or collection

""" The (in) operator checks for the presenc eof a value in a container (list, tuple, set or string) and returns a Boolean value (True or False)
Syntax:
value in container
negation: to check if a an element is not present, you use the not_in operator
value not in container
(in) returns True if the value is found in the container, otherwise it returns False
(Not in) returns True if the value is not found in the container, otherwise it returns False
"""
# The behavior of the (in) operator depends on the container type

# Lists and tuples (sequences)
data_files = ['sales.csv', 'inventory.csv', 'customers.csv']
#check if a file is in the list
if 'users.txt' in data_files:
    print("File found")
else:
    print("File not found")  # Output: File not found

if 'new_data.json' not in data_files:
    print("File not found in the list")  # Output: File not found in the list


# Strings
data_record = '2024-01-15, error 404 - Not found'

if 'error' in data_record:
    print("Error found in record")  # Output: Error found in record


# Sets (Optimised for speed)
""" For Data scientists, using (in) with sets is crucial because sets are optimised for near instantaneus membership checks,
this is the fastest way to check for membership in Python, regardless of the set size"""
unique_ids = {101, 102, 103, 104, 105}
is_present = 103 in unique_ids
print(f"ID 103 check: {is_present}")  # Output: ID 103 check: True

is_absent = 999 in unique_ids
print(f'ID 999 check: {is_absent}')  # Output: ID 999 check: False

your_id = input("Enter your ID: ")
if int(your_id) in unique_ids:
    print("Access granted")
else:
    print("Access denied")

# Dictionaries (keys only)
user_metrics = {'user_id': 55, 'sessions': 12, 'country': 'US'}
print('sessions'in user_metrics)  # Output: True

print('USA' in user_metrics)  # Output: False
#To check for a value, you muse specify the .values() method
print('USA' in user_metrics.values())  # Output: True

# Data Science Application: conditional filtering 
# THe most common use is within conditional logic to filter or control flow based on calssification or status.
category = 'A'
if category in ('A', 'B', 'C'):
    print("High priority category")  # Output: High priority category
elif category in ('D', 'E'):
    print("Standard priority category")
else:
    print("Low priority category")