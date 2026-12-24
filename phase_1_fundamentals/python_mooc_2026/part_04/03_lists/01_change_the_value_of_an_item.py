# Programming Exercise: Change the value of an item
# University of Helsinki Python MOOC
#
# Task:
# Start with [1, 2, 3, 4, 5]; loop asking for an index (stop on -1) and a new value,
# replace the element at that index, and print the updated list (no main guard).
#
# Sample output:
# index 0, value 10  -> [10, 2, 3, 4, 5]
# index 2, value 250 -> [10, 2, 250, 4, 5]
# index 4, value -45 -> [10, 2, 250, 4, -45]
# index -1           -> (stop)

# Write your solution here
my_list = [1 , 2 , 3 , 4 , 5 ]
index = 0
while True  :
    index = int(input("Index:"))
    if index == -1 :
        break
    new_value = int(input("New Value:"))
    my_list[index] = new_value
    print(my_list)


