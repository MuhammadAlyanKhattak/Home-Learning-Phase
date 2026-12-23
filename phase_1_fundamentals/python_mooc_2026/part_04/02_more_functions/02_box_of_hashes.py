# Programming Exercise: A box of hashes
# University of Helsinki Python MOOC
#
# Task:
# Define box_of_hashes(height) taking an integer argument and print a 10-wide
# rectangle of '#' characters of height `height` by calling line(10, "#").
#
# Sample output:
# box_of_hashes(5) -> 5 rows of ##########
# box_of_hashes(2) -> 2 rows of ##########


def line(number, string):
    if string == "":
        print(number * "*")
    else:
        string = string[0]
        print(number * string)

def box_of_hashes(height):
    # You should call function line here with proper parameters
    loop_number = 0
    while loop_number < height :
        #function call
        line(10 , "#")
        loop_number = loop_number + 1

if __name__ == "__main__":
    box_of_hashes(5)
