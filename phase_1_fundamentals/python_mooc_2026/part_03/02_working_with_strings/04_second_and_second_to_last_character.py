# Programming Exercise: Second and second to last characters
# University of Helsinki Python MOOC
#
# Task:
# Ask for a string and check if its second character and second-to-last character match;
# print "The second and the second to last characters are <char>" if equal, or
# "The second and the second to last characters are different" otherwise.
#
# Sample output:
# "python" -> The second and the second to last characters are different
# "pascal" -> The second and the second to last characters are a

#Solution :
user_input = input("Please type in a string: ")
# second_last = len[user_input]
# second = user_input[2]

if user_input[-2] == user_input[1]:
    print(f"The second and the second to last characters are {user_input[1]}")
else:
    print("The second and the second to last characters are different")
