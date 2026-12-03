# Programming Exercise: FizzBuzz
# University of Helsinki Python MOOC
#
# Task:
# Ask for an integer and print "Fizz" if divisible by 3, "Buzz" if divisible by 5,
# "FizzBuzz" if divisible by both, or nothing if neither.
#
# Sample output:
# 9  -> Fizz
# 7  -> (no output)
# 20 -> Buzz
# 45 -> FizzBuzz
# The % symbol gives the leftover (remainder) after dividing two numbers.
# If the leftover is 0, the number divides evenly.
#
# Example:
# 10 % 3 = 1   (3 goes into 10 three times, with 1 leftover)
# 9 % 3 = 0    (3 goes into 9 three times, with 0 leftover)

#Solution:
number = int(input("Number:"))

if number  % 5 == 0 and number % 3 == 0:
    print("FizzBuzz")
elif number % 5 == 0:
    print("Buzz")
elif number % 3 == 0  :
    print("Fizz")