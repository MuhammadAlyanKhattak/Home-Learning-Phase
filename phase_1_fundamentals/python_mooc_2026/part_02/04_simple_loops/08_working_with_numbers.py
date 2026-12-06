# Programming Exercise: Working with numbers
# University of Helsinki Python MOOC
#
# Task:
# Read integers until 0 (excluded from stats) and print:
# - Part 1: total count ("Numbers typed in <n>")
# - Part 2: sum ("The sum of the numbers is <s>")
# - Part 3: mean ("The mean of the numbers is <m>")
# - Part 4: positive and negative counts ("Positive numbers <p>", "Negative numbers <neg>")
#
# Sample output:
# 5, 22, 9, -2, 0 ->
# Numbers typed in 4
# The sum of the numbers is 34
# The mean of the numbers is 8.5
# Positive numbers 3
# Negative numbers 1

#Solution :
print("Please type in integer numbers. Type in 0 to finish.")
number_count = 0
sum = 0
mean = 0
positive = 0
negative = 0
while True:
    user_number = int(input("Number:"))

    if user_number == 0 :
            print("... the program asks for numbers")
            print(f"Numbers typed in {number_count} ")
            print(f"The sum of the numbers is {sum}")
            print(f"The mean of the numbers is {mean}")
            print(f"Positive numbers {positive}")
            print(f"Negative numbers {negative}")
            break
    if user_number != 0 :
     number_count = number_count + 1
     sum = sum + user_number
     mean = sum / number_count
     if user_number > 0:
         positive = positive + 1
     if 0 > user_number :
        negative = negative + 1




