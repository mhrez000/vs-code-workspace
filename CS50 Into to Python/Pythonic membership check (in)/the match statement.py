""" The match statement is a powerful feature introduced in Python 3.10 that simplies complex conditional logic, especially when you need to compare 
a single value or object against multuple possible patters. It is often refrerred to as Structural Pattern Matching.
Think of it as a more flexible and robust alternative to a long chain of if/elif/else statements or a disctionary mapping for decision making.

The Match statement structure
the match statement evalutes a single subject expression and attemps to match it against various vase patterns

syntax: 
match subject:
    case pattern1:
        #Code block to run if subject matches pattern1
        # (This is the only block that executes)
    case pattern2:
        #code block to run if subject matches pattern2
    case_: The wildcard (_) acts like an else block, matching anything if all preceding cases fail.
        #The wildcard or catch all pattern.
        # Code block to run if no other pattern matches"""

# Simple values matching (like a switch)
"""This is the most straightforward use, similar to a switch statement in other languages, but cleaner than a long if/elif chain"""
status_code = 200
match status_code:
    case 200:
        print("Success: Data transfer complete.")
    case 404:
        print("Error: Rource not found.")
    case 500:
        print("Critical: Server internal error.")
    case _: 
        print(f"Unknown status code {status_code}")

# Sequence and List matching
""" The match statement can check the structure, length and contents of lists or tuples
Data Science Example: processing coordinate data based on its dimentions"""
point = (10, 20,5)
match point:
    case [x, y]:
        print(f"2D [pomt: ({x}, {y})]")
    case [x,y,z]:
        print(f"3D point: ({x},{y},{z})")
    case _:
        print("Point dimension not recognised")

# Matching with variables (binding)
""" You can assign parts of the subject to variables inside the case block
Data Science example: Extracting specific error details from a structured log"""
log_entry = ["Error", "Timeout", "User_id_99", 503]

match log_entry:
    case["Error", type, user_id, code]:
        print(f"Detected{type} for {user_id} (code: {code}).")
    case ["INFO", *rest]:
        print(f"informational log: {rest}")
    case _:
        print("Unstructured log.")

# Matching with the IF guard
""" You can add an if guard after a pattern to impose an additional condition that must be met for the case to execute
Data Science Example: Handling a list of extreme values only if the length exceeds a certain safety threshold"""
data_spike = [9.1, 9.5, 9.9]

match data_spike:
    # Binds 'spikes' to the list, but only executes if the length is > 2
    case spikes if len(spikes) > 2:
        print(f"Warning! Detected {len(spikes)} extreme values.")
    case _:
        print("Data spike is minor.")
# Output: Warning! Detected 3 extreme values.

"""Why Use match in Data Science?
Cleaner Code: Replaces long, nested if/elif/else structures, especially for configuration loading or data validation.

Decomposition: Allows you to easily check the structure of complex data objects (like nested lists or dictionaries) 
and extract (bind) variables from them in a single, readable line.

Handling Enums/Status: Ideal for processing results from functions or libraries that return a fixed set of possibilities 
(e.g., model status, API responses)"""