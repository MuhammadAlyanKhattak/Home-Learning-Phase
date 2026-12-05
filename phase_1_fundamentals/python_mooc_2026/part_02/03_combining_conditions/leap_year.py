# Programming Exercise: Leap year
# University of Helsinki Python MOOC
#
# Task:
# Ask for a year and print whether it is a leap year: divisible by 4,
# except centuries (divisible by 100) unless also divisible by 400.
#
# Sample output:
# 2011 -> That year is not a leap year.
# 2020 -> That year is a leap year.
# 1800 -> That year is not a leap year.

#Solution:

#Conditions to be met to be a leap year:
# 1. Divide Evenly by 400 .
# once condition 1 is passed only then go to second one
# 2.Divide by 100 =
# If evenly divide its not a leap year stop . !
# if not evenly divided it can continue :
#3.divide by 4
# if evenly divided its a leap year
#if not its not a leap year

given_year = int(input("Please type in a year:"))

if given_year % 400 == 0:
    print("That year is a leap year.")
elif given_year % 100 != 0:

    if given_year % 4 == 0:
      print("That year is a leap year.")
    else:
     print("That year is not a leap year.")


else:
     print("That year is not a leap year.")






