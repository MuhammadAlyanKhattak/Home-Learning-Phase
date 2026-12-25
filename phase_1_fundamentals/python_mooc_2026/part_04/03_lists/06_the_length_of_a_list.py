# Programming Exercise: The length of a list
# University of Helsinki Python MOOC
#
# Task:
# Define length(my_list) taking a list argument and returning its length.
#
# Sample output:
# [1, 2, 3, 4, 5] -> The length is 5
# [1, 1, 1, 1]    -> The length is 4

# Write your solution here
# You can test your function by calling it within the following block
def length(my_list):
    list_length = len(my_list)
    return list_length


if __name__ == "__main__":
    my_list = [3, 6, -4 , 5]
    result = length(my_list)
    print(result)
    #or
    # print(length(my_list))

