# Programming Exercise: The shortest in the list
# University of Helsinki Python MOOC
#
# Task:
# Define shortest(my_list) taking a non-empty list of non-empty strings and
# returning the shortest string in the list.
#
# Sample output:
# ["first", "second", "fourth", "eleventh"]              -> first
# ["adele", "mark", "dorothy", "tim", "hedy", "richard"] -> tim

# Write your solution here
# to get the shortest string i have to first get out the len of each and then  min(the list of len) and then return for example the 4 one example in my_list in it first is the shortest with the 4 one right so the challange difference from previous one is that i have to find the from my_list take the original one but how

# its different the thing is i can find what is the shortest number right like this time the first which has 4 and min will take out 4 only problem remaining is that 4 is like now in my_list how do it know what has for wait i can take the min numbe right and then loop toward each of user_list string and thru each string if len() = min() which is 4 break the loop and return that value  step by step for this :
#  1: Loop i thru my_list and get len of (i) and store it in length_index
# 2: now we have list with len of each string
# 3 :

def shortest(my_list):
    length_index = []
    for i in my_list :
        len_i = len(i)
        length_index.append(len_i)
    shortest_num = min(length_index)
    for n in my_list :
        len_n = len(n)
        if len_n == shortest_num :
            return n




if __name__ == "__main__":
    my_list = ["first", "second", "fourth", "eleventh"]

    result = shortest(my_list)
    print(result)
