# Programming Exercise: The range of a list
# University of Helsinki Python MOOC
#
# Task:
# Define range_of_list(my_list) taking a list of integers and returning the
# difference between the largest and smallest values (max - min).
#
# Sample output:
# [1, 2, 3, 4, 5] -> The range of the list is 4

# Write your solution here
def range_of_list(my_list):
    largest_number = max(my_list)
    smallest_number =min(my_list)
    answer = largest_number - smallest_number
    return answer
# You can test your function by calling it within the following block
if __name__ == "__main__":
    my_list = [3, 6, -4]
    result = range_of_list(my_list)
    print(result)


