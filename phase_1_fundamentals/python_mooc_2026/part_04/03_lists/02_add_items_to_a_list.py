# Programming Exercise: Add items to a list
# University of Helsinki Python MOOC
#
# Task:
# Ask how many items to add, read that many values one by one into a list
# in order, and print the list (no main guard).
#
# Sample output:
# 3 items (10, 250, 34) -> [10, 250, 34]
# Write your solution here
items = int(input("How many items: "))
user_output = []
item_number = 0
while item_number < items:
    item_number += 1
    user_input = int(input(f"Item {item_number}: "))
    user_output.append(user_input)


print(user_output)
