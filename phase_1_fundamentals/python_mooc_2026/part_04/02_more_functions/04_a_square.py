# Programming Exercise: A square
# University of Helsinki Python MOOC
#
# Task:
# Define square(length, character) taking an integer side length and a character,
# and print a `length` x `length` square by calling line(length, character).
#
# Sample output:
# square(5, "*") -> 5x5 '*' square
# square(3, "o") -> 3x3 'o' square



#Solution :

# Copy here code of line function from previous exercise
def line(number, string):
    if string == "":
        print(number * "*")
    else:
        string = string[0]
        print(number * string)

def square(size, character):
    loop_count = 0

    # You should call function line here with proper parameters
    while loop_count < size :
        line(size, character)
        loop_count += 1
# You can test your function by calling it within the following block
if __name__ == "__main__":

    square(5, "*")
