# In python conditions rely primarily on the keywords if elif and else
# The if statement = the code block indented under if runs only if the condition evaluates to True
if condition_is_true:
    code to execute

sample_size = 500
if sample_size < 1000:
    print("warning: small sample size. result may not generalise")

# The else statement = the code block indented under else runs only if the condition evaluates to False
if condition:
    #code if True
else:
    #code if False

n_rows = 15000
if n_rows < 1000:
    print("warning: small sample size. result may not generalise")
else:
    print("sample size looks good")

# the elif statement = short for else if, allows you to check multiple conditions in sequence
if condition_1:
    #code if condition_1 is True
elif condition_2:
    #code if condition_2 is True
else:
    #code if neither condition is True

f1_score = 0.65
if f1_score < 0.5:
    print("model is performing poorly")
elif f1_score < 0.75:
    print("model is performing okay")
else:
    print("model is performing well")

# Compound conditions (and , or, not)
# You can combine multiple conditions using the keywords and, or, and not
if condition_1 and condition_2: #True if both conditions are True
    #code if both conditions are True
if condition_1 or condition_2: #True if at least one condition is True
    #code if at least one condition is True
if not condition: # True if condition is False
    #code if condition is False

is_outlier= True
p_value = 0.03
if is_outlier and p_value < 0.05:
    print("Flagged: significant result driven by an outlier")
elif is_outlier or p_value < 0.05:
    print("Review: check for signigicance or data quality issue.")
else:
    print("data ok")

# Nested conditions
# You can also nest conditions within each other
if condition_1:
    if condition_2:
        #code if both condition_1 and condition_2 are True
    else:
        #code if condition_1 is True but condition_2 is False
model_accuracy = 0.85
model_fairness = 0.65
if model_accuracy > 0.8:
    if model_fairness > 0.7:
        print("Model is accurate and fair")
    else:
        print("Model is accurate but may have fairness issues")


# Advanced applications(ternary & data filtering)
# Ternary operator (conditional expression) = a one-liner conditional statement, this provides a one line shorcut for assigning a value to a variable based on 
# a condition. It is much cleaner than a muli line if/else block when the goal is just assignement.
#syntax
variable = value_if_True if condition else value_if_false

prediction_prob = 0.65
#assign 1 if probability is >= 0.5, otherwise assign 0
predicted_value = 1 if prediction_prob >= 0.5 else 0
print(f"predicted value: {predicted_value}")


# conditonal logic with pandas (masking)
# In data science, you rarely use simple if/else on single variables. You often apply conditions across entire columns of data using the Pandas library.
# The concept is to create a boolean mask (a series of True/False values) based on a condition, and then use that mask to filter or manipulate the DataFrame.
# Data science example: filter rows in a DataFrame where a certain condition is met
high_earner_mask = (df['salary']>100000) & (df['age']<30) #create the condition (the boolean mask)
#use the mask to filter the DataFrame
yound_high_earners = df[high_earner_mask] 
print(f"number of young high earners: {len(yound_high_earners)}")
# This example creates a mask to identify rows where the salary is greater than 100,000 and age is greater than 30, then filters the DataFrame to include only those rows.