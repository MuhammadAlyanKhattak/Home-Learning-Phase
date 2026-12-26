# Programming Exercise: Even numbers
# University of Helsinki Python MOOC
#
# Task:
# Define even_numbers(my_list) taking a list of integers and returning a new list
# with only the even integers, leaving the original list unchanged.
#
# Sample output:
# [1, 2, 3, 4, 5] -> original [1, 2, 3, 4, 5], new [2, 4]

# Write your solution here
def even_numbers(my_list) :
    even_numbers = []
    for i in my_list :
        if i % 2 == 0 :
            even_numbers.append(i)

    return even_numbers

if __name__ == "__main__":
    my_list = [1, 2, 3, 4, 5]
    new_list = even_numbers(my_list)
    print("original", my_list)
    print("new", new_list)
