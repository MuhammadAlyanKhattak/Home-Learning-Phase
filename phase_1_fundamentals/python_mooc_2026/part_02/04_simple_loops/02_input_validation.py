# Programming Exercise: Input validation
# University of Helsinki Python MOOC
#
# Task:
# Loop asking for integers: print "Invalid number" if below zero, print sqrt(n)
# (using from math import sqrt) if above zero, and print "Exiting..." to stop on 0.
#
# Sample output:
# 16 -> 4.0
# 4  -> 2.0
# -3 -> Invalid number
# 1  -> 1.0
# 0  -> Exiting...

#Solution:
from math import sqrt

while True :
    given_number = int(input("Please type in a number: "))

    if given_number < 0:
        print("Invalid number")
    if given_number > 0:
        print(sqrt(given_number))
    elif given_number == 0 :
        print("Exiting...")
        break
