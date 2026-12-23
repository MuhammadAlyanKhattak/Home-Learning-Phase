# Programming Exercise: Line
# University of Helsinki Python MOOC
#
# Task:
# Define line(length, text) taking an integer and a string; print a line of
# `length` characters using text[0], or '*' if text is empty.
#
# Sample output:
# line(7, "%")   -> %%%%%%%
# line(10, "LOL") -> LLLLLLLLLL
# line(3, "")    -> ***



# Write your solution here
# You can test your function by calling it within the following block
def line( number  , string ) :
    # i gotta  number = print string as many times
    # if number = 5
    # print x * 5 = xxxxx
    if string == "" :
        print ( number * "*")

    else :
        string = string[0]
    # if string != "":
        print ( number * string)



if __name__ == "__main__":
    line(7, "LOL")
    line(10,"")


