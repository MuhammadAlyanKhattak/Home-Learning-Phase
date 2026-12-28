# Programming Exercise: Everything reversed
# University of Helsinki Python MOOC
#
# Task:
# Define everything_reversed(my_list) taking a list of strings and returning a new
# list with both the item order and each string's characters reversed.
#
# Sample output:
# ["Hi", "there", "example", "one more"] -> ['erom eno', 'elpmaxe', 'ereht', 'iH']
# Write your solution here
# Thought Process :


# Concepts :
#  Two things = 1: Reverse words in the list  2: Reverse Characters  of the reversed words list
# Steps :
# 1:basic syntax for thing 1 , thats it nothing more
# 2:
# 3:
# 4:
# 5:
# 6:
def everything_reversed(my_list) :
    reverse_list = my_list[::-1]
    reverse_character = []

    for i in reverse_list :
        reverse  =  i[::-1]
        reverse_character.append(reverse)
    return reverse_character





if __name__ == "__main__" :
    my_list = ["Hi", "there", "example", "one more"]
    new_list = everything_reversed(my_list)
    print(new_list)
