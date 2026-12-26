# Programming Exercise: The sum of positive numbers
# University of Helsinki Python MOOC
#
# Task:
# Define sum_of_positives(my_list) taking a list of integers and returning
# the sum of all strictly positive values (> 0).
#
# Sample output:
# [1, -2, 3, -4, 5] -> The result is 9


# Write your solution here
def sum_of_positives(my_list):
    my_list_length =  len(my_list)
    index_count = 0
    user_list = []
    while index_count < my_list_length :
        current = my_list[index_count]
        index_count +=  1
        if current > 0 :
            user_list.append(current)

    sum_positive = sum(user_list)
    return sum_positive




if __name__ == "__main__":
    my_list = [2, -2, 3, -4, 6]
    result = sum_of_positives(my_list)
    print("The result is", result)
