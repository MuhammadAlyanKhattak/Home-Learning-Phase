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


