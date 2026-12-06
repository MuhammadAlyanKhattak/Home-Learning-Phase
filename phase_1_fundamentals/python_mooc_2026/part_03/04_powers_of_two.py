# Programming Exercise: Powers of two
# University of Helsinki Python MOOC
#
# Task:
# Ask for an upper limit and print powers of two starting at 1 (1, 2, 4, 8, ...)
# up to the limit inclusive, without using "while true". big T
#
# Sample output:
# 8   -> 1, 2, 4, 8
# 20  -> 1, 2, 4, 8, 16
# 100 -> 1, 2, 4, 8, 16, 32, 64

#Solution:
#int(input("Upper limit: "))

user_input = int(input("Upper limit: "))
powers =  1
print (powers)
while  powers < user_input:
    powers = powers * 2
    if user_input >= powers:
        print (powers)


