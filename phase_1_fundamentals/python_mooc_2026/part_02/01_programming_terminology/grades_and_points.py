# Programming Exercise: Grades and points
# University of Helsinki Python MOOC
#
# Task:
# Ask for points and print the corresponding grade:
# under 0 -> impossible!, 0-49 -> fail, 50-59 -> 1, 60-69 -> 2,
# 70-79 -> 3, 80-89 -> 4, 90-100 -> 5, above 100 -> impossible!
#
# Sample output:
# 37 -> Grade: fail
# 76 -> Grade: 3
# -3 -> Grade: impossible!

# Solution:

given_number = int(input("How many points [0-100]:"))

if   given_number < 0  or given_number > 100:
    print("impossible!")
elif   0 <= given_number  <= 49:
    print("fail")

elif 50 <= given_number  <= 59:
    print("Grade: 1")

elif 60 <= given_number   <= 69:
    print("Grade: 2")

elif 70 <= given_number  <= 79:
    print("Grade: 3")

elif 80 <= given_number <= 89:
    print("Grade: 4")

elif 90 <= given_number <= 100:        
    print("Grade: 5")    