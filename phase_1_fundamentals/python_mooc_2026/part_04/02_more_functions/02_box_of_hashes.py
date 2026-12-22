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
