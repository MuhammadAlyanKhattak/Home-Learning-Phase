# Programming Exercise: The length of the longest in the list
# University of Helsinki Python MOOC
#
# Task:
# Define length_of_longest(my_list) taking a list of strings and returning
# the character length of the longest string.
#
# Sample output:
# ["first", "second", "fourth", "eleventh"]              -> 8
# ["adele", "mark", "dorothy", "tim", "hedy", "richard"] -> 7

# Write your solution here
# the loop go thru each index and calculate its character and the character number is saved in a list one by one  and then max tell us the largest integer in a list so we used that on it and that is the length of largest string
def length_of_longest(my_list):
    length_index = []
    for i in my_list :
        len_i = len(i)
        length_index.append(len_i)
    max_index = max(length_index)
    return max_index




if __name__ == "__main__":
    my_list = ["first", "second", "fourth", "eleventh"]

    result = length_of_longest(my_list)
    print(result)
