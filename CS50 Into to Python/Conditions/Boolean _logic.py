# In python the two main logical operator are and and or, the result of any bookean operation is always a boolean value (True or False)
# The and operator = requires all condition it link to be True for the combined expression to be True. If even one condition if False the whole expression is False
is_high_income = 85000 > 8000 # True
is_young = 28 < 30 # True
is_eligible_for_loan = is_high_income and is_young # True because both conditions are True
print(is_eligible_for_loan) # True 
# Short circuting = Python evalues and expression from left to right. If the first condition if False, python immediately stops and returns False without
# checking the second condition. This is called short-circuiting and can be useful for improving performance and avoiding errors. (preventing division by zero)



# The or operator = requires at least one of the conditions it links to be True for the combined expression to be True. If all conditions are False the whole expression is False
is_vip_customer = True
has_purchased_recently = False
is_eligible_for_discount = is_vip_customer or has_purchased_recently # True because at least one condition is True
print(is_eligible_for_discount) # True


# Combing and precendence
# You can combine and and or within a single condition. You should always uyse parantheses () to make the intended order of operations explicit as the 
# and operator has higher precendence than or (meaning nad is evaluated before or)

#complex data filtering example
is_outlier = True
impact_score = 0.95
recent_purchase = 1500
if is_outlier or (impact_score >0.9 and recent_purchase >1000):
    print("Action requried: Investigate this record")
else:
    print("Record looks good")
# In this example the condition inside the parantheses is evaluated first due to the higher precendence of and. If both impact_score >0.9 and recent_purchase >1000
# are True then the whole expression inside the parantheses is True, making the overall condition True due to the or operator. If either of those conditions is False
# then the expression inside the parantheses is False, and the overall condition depends solely on the value of is_outlier.