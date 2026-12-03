Things i will learn :
Part 2
Combining conditions
Learning objectives
After this section

You will know how to use the operators and, or and not in conditions
You will be able to write nested conditionals

Things i learned :

You can combine conditions with the logical operators and and or. The operator and specifies that all the given conditions must be true at the same time. The operator or specifies that at least one of the given conditions must be true.


For example, the condition number >= 5 and number <= 8 determines that number must simultaneously be at least 5 and at most 8. That is, it must be between 5 and 8.

number = int(input("Please type in a number: "))
if number >= 5 and number <= 8:
    print("The number is between 5 and 8")
    





