# Programming Exercise: A triangle
# University of Helsinki Python MOOC
#
# Task:
# Define triangle(size) taking an integer argument and print a right-aligned-left
# '#' triangle of height and width `size` by calling line(i, "#") for i from 1 to size.
#
# Sample output:
# triangle(6) -> rows of 1 to 6 '#' characters
# triangle(3) -> rows of 1 to 3 '#' characters

# Copy here code of line function from previous exercise
def line(number, string):
    if string == "":
        print(number * "*")
    else:
        string = string[0]
        print(number * string)

def triangle(size):
    number = 1
    while number <= size :
    # You should call function line here with proper parameters
        line(number , "#")
        number += 1

# You can test your function by calling it within the following block
if __name__ == "__main__":
    triangle(6)
