""" 
The for loop is used to Iterate over a sequence ( like a list, string or tuple or range) or any other iterable object. It is designed for situations
where you know or can easily determine, the number of iterations needed.
Syntax:
for item in iterable:   
    # code block to be executed for each item
   """
feature_names = ["age", "Income", "Education", "Experience"]
for feature in feature_names:
    print(f"Analysing distribution of feature: {feature}")

# Using for loop with range()'
"""When we need to execute a loop a specific number of times, or need an index, you use the built in range() function.
Syntax:
range(stop), range(start, stop), range(start, stop, step)"""

num_epochs = 5
for epoch in range(num_epochs):
    print (f"---Running Epoch {epoch +1}---", end = " ")

# Iterating with index and value (enumerate())
""" When you need both the index and the value from a sequence during iteration, you can use the built-in enumerate() function.""" 
predictions = [0.85, 0.92, 0.45, 0.99, 0.76]
for index, score in enumerate(predictions):
    if score < 0.5:
        print(f"low confidence prediction at index {index} with score {score:.2f}")

# The While loop (conditional Repetition)
""" The while loop execures a block of code as long as a specified condition remains True. It is used when you dont know exactly how many
times you need to loop, but you know the condition that must be met to stop
A while loop requires a condition and a way to ecentually change that condition to False (usually by incrementing a counter or modifying a state variable)
syntax: 
While condition is True:
    # code block to be executed repeatedly
    # IMPORTANT: ensure the condition will eventually become False to avoid infinite loops"""

current_error = 1.0 #initial error value
target_threshold = 0.05
iteration = 0
while current_error > target_threshold: 
    iteration += 1
    #simulate error reduction (e.g in gradient Descent)
    current_error /=2
    print(f"Iteration {iteration}: Current error = {current_error:.4f}")
    #safety break to precent infinite loops in real scenario 
    If iteration > 10:
        break
print("model converged!")

# Loop control statement: 
""" These statements allow you to modify the noraml execution flow of any loop (for or while)"""

# Break statement = immediately terminates the loop, skipping any remaining iterations
# Use case: Found the data you need, no need to check the rest of the list
file_list = ["a.csv", "b.csv", "c.csv", "data.csv", "d.csv"]
target_file = "c.csv"
for filename in file_list: 
    if filename == target_file:
        print(f"Success: found {target_file}")
        break
    print(f"checking {filename} ...")

# Continue statement = skips the current iteration and moves to the next one
"""Use case: Enccountered a bad data point, skip it and move to the next"""
data_points = [10,5,-999,None,20,15]
clean_data = []

for point in data_points:
    if point < 0:
        print(f"Skipping invalid data point: {point}")
        continue # Skips to the next point
    clean_data.append(point)

print(f"cleaned data: {clean_data}")
#output: cleaned data: [10, 5, 20, 15]

#Nested Loops = a loop inside another loop
""" Use case: Comparing elements across two different lists or matrices
A nested loop consists of an outer loop and one or more inner loops.       How They Work
The outer loop begins its first iteration.
The inner loop starts and completes all of its iterations for that single iteration of the outer loop.
Once the inner loop finishes, the outer loop proceeds to its second iteration.
The inner loop then restarts and completes all of its iterations again.
This continues until the outer loop finishes. If the outer loop runs $N$ times and the inner loop runs $M$ times, the code inside the inner loop executes 
$N imes M$ times."""

# Thus is the most common use of nested loops: iterating through rows and then columns of a grid like structure.
groups = [
    ["Alice", "Bob"],
    ["Charlie", "David"],
    ["Eve", "Frank"],
] 
for i in range(len(groups)): # Outer loop iterates over each group
    print(f"Group {i + 1}:")
    print(f"--- Processing Group {i +1} ---")
    for member in groups[i]:  # Inner loop iterates over each member in the group
        print(f" - Analysing:{member}")


#Pairwise comparison: a key use case is performing an operation on every combination of items, such as calculating the 
# distance or correlation between all pairs of features or cities
cities = ['NYC', 'LA', 'Chicago']
metrics = ['Population', 'GDP']

# Outer loop: Selects the first element for comparison (City 1)
for city1 in cities:
    
    # Inner loop: Selects the second element for comparison (City 2)
    for city2 in cities:
        
        # We don't want to compare a city to itself
        if city1 != city2:
            print(f"Calculating potential trade between {city1} and {city2}...")
            
            # You could add another inner loop here to iterate over metrics
            # for metric in metrics:
            #     print(f"  Checking {metric} relationship.")

#Nested while loops
# Outer condition: Stop after a maximum number of major simulation cycles
max_cycles = 3
current_cycle = 1

while current_cycle <= max_cycles:
    print(f"\n[CYCLE {current_cycle}] Starting data validation...")
    
    # Inner condition: Continue cleaning the data until error count is 0
    error_count = 5 
    
    while error_count > 0:
        error_count -= 1 # Simulate correcting one error
        print(f"  - Cleaning pass: {error_count} errors remaining.")
        
        if error_count == 0:
            print("  - Data is clean for this cycle.")

    current_cycle += 1 # Advance to the next major cycle