# Programming Exercise: All the longest in the list
# University of Helsinki Python MOOC
#
# Task:
# Define all_the_longest(my_list) taking a list of strings and returning a new
# list of all strings with the maximum length, preserving original order.
#
# Sample output:
# ["first", "second", "fourth", "eleventh"]              -> ['eleventh']
# ["adele", "mark", "dorothy", "tim", "hedy", "richard"] -> ['dorothy', 'richard']

# Thought Process :
# Task : The function should return a new list containing the longest string in the original list. If more than one are equally long, the function should return all of the longest strings.

# What it would do :
# 1: take list as argument
# 2: Make a for loop as take my_list len each one by one .
# 3: make a list of it by append  all the for loop len(my_list) numbers
# 4: now for return list max(listthatcontaninslen)
# 5: now u got one max but what if more than one are equally long ?
# 6: for this we go thru (my_list)  in for loop one by one and take each value out that is equal to len(my_list) of max so for example 7 hte max character number we would say for i in loop if i == max(my_list)
# 7: create new list and we append that .i so now we have the same numberof values one ina list and return it

# Write your solution here
def all_the_longest(my_list) :
    length_character = []
    for i in my_list :
        length_i =  len(i)
        length_character.append(length_i)

    # now i have all the length of list strings
    max_length_character = max(length_character)

    final_list = []
    for n in my_list :
        length_n =  len(n)
        if length_n == max_length_character :
            final_list.append(n)

    return final_list




if __name__ == "__main__" :
    my_list = ["first", "second", "fourth", "eleventh"]

    result = all_the_longest(my_list)
    print(result) # ['eleventh']

