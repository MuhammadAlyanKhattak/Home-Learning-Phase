# Programming Exercise: Arithmetic mean
# University of Helsinki Python MOOC
#
# Task:
# Define mean(my_list) taking a list of integers and returning its arithmetic mean.
#
# Sample output:
# [1, 2, 3, 4, 5] -> mean value is 3.0

# Write your solution here
# You can test your function by calling it within the following block
def mean(my_list):
    list_sum =  sum(my_list)
    list_count = len(my_list)
    answer =list_sum / list_count
    return answer
if __name__ == "__main__":
    my_list = [3, 6, -4]
    result = mean(my_list)
    print(result)

