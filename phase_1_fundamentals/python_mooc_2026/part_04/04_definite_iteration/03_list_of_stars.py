# Programming Exercise: List of stars
# University of Helsinki Python MOOC
#
# Task:
# Define list_of_stars(numbers) taking a list of integers and print a line of
# '*' characters for each number, with length equal to that number.
#
# Sample output:
# [3, 7, 1, 1, 2] -> ***, *******, *, *, **


# Write your solution here
def list_of_stars(values) :
    for i in values:
        print("*" * i)



if __name__ == "__main__":
    list_of_stars([3, 7, 1, 1, 2])
