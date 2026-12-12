# Programming Exercise: Mean
# University of Helsinki Python MOOC
#
# Task:
# Define mean(a, b, c) taking three integer arguments and print their arithmetic mean.
#
# Sample output:
# mean(5, 3, 1)  -> 3.0
# mean(10, 1, 1) -> 4.0


# Thought Process :


# Solution :
# Write your code here
# Testing the function
def mean(a, b, c):
    result = (a + b + c) / 3
    print(result)


if __name__ == "__main__":
    mean(5, 3, 1)
