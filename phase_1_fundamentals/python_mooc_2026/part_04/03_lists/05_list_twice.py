# Programming Exercise: List twice
# University of Helsinki Python MOOC
#
# Task:
# Loop asking for items (stop on 0, print "Bye!"); after each addition,
# print the list in insertion order and sorted ascending (no main guard).
#
# Sample output:
# 3 -> [3], [3]
# 1 -> [3, 1], [1, 3]
# 9 -> [3, 1, 9], [1, 3, 9]
# 5 -> [3, 1, 9, 5], [1, 3, 5, 9]
# 0 -> Bye!

# Write your solution here
user_list = []
while True :
    user_input = int(input("New item: "))
    if user_input == 0 :
        break
    user_list.append(user_input)
    print(f"The list now: {user_list}")
    in_order = sorted(user_list)
    print(f"The list in order: {in_order}")

print("Bye!")

