# Programming Exercise: Powers of base n
# University of Helsinki Python MOOC
#
# Task:
# Ask for an upper limit and a base, then print powers of that base starting at 1
# up to the limit inclusive, without using "while true". *big true*
#
# Sample output:
# 27, base 3      -> 1, 3, 9, 27
# 1234567, base 10 -> 1, 10, 100, 1000, 10000, 100000, 1000000

#Solution:

upper_limit = int(input("Upper limit: "))
base = int(input("Base: "))
# upper_limit = 27
# base = 3
output_user = 1
print(output_user)
while output_user < upper_limit:
    output_user = output_user * base
    if output_user <= upper_limit:
        print(output_user)



