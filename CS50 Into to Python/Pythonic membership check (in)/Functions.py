"""
Defining a function in Python
syntax:
 def function_name (parameter1, parameter2):
docstring: explains functions purpose, parameters and return value.
    result = parameter1 + parameter2
    return result
    
    Calling the function
    output = function_name(5, 10)
    print(output)  # Output: 15
    """
def square(number):
    """
    This function returns the square of a given number.
    
    Parameters:
    number (int or float): The number to be squared.
    
    Returns:
    int or float: The square of the input number.
    """
    return number * number
area = square(7)
print(f"The area is: {area}")  # Output: The area is: 49

def check_sum_threshold (feature_list, threshold):
    """
    Calculates the sum of a list and checks if it exceeds a threshold.

    arguments:
    feature_list(List): A list of numerical values.
    threshold (int or float): The boundary value.

    Returns:
    tuple: (bool, float) True if sum > threshold, and the total sum.
    """
    total = sum(feature_list)
    if total > threshold:
        return True, total
    else:
        return False, total
    
sales_data = [150,210,80,400]
is_high, score = check_sum_threshold(sales_data, 700)

print(f"Threshold exceeded: {is_high}") # Output: Threshold exceeded: True
print(f"Total Score: { score}")  # Output: Total Score: 840")

import numpy as np
def prep_for_modeling(data, scale = True):
    """
    prepares a list of numerical data by applying a log transformation and optionally scaling it to a 0-1 range.
    Args:
         data(list): A list of numerical features.
         scale (bool, optional): whether to apply min-max scaling. Defaults to True.
         
    Returns:
        List: the list of processed data.   
"""
    log_transformed = [np.log1p(x) for x in data]  # log1p to handle zero values

    processed_data = log_transformed

    if scale:
        min_val = min(processed_data)
        max_val = max(processed_data)

        if max_val != min_val:
            processed_data = [(x - min_val) / (max_val - min_val) for x in processed_data]
    return processed_data
raw_data = [1, 5, 20, 100, 500]
scaled_fetures = prep_for_modeling(raw_clicks)
print(f"Scaled (0-1): {scaled_features[:3]}...")
  # Output: Scaled (0-1): [0.0, 0.2304489213782736, 0.4608978427565472, 0.6913467641348208, 1.0]