# n = 10 # number of layers in the pyramid
# row = "*"

# while n > 0 :
#     print(" " * n + row)
#     row = row + "**"
#     n =  n -  1



# input_string = input("Please type in a string: ")
# print(input_string)
# print("-"*len(input_string))
# total characters of input string multipled by -
# print("1"*len(input_string))


# input_string = input("Please type in a string: ")
# print(input_string[0] , input_string[1] , input_string [3]
# +  " paprazzi")



# input_string = input("Please type in a string: ")
# # input_string = "mango"
# print("First character: " + input_string[0])
# # print("Last character: " + input_string[len(input_string) - 1])
# print("Last character: " + input_string[-1])


# python solves inner math first so = []
# input_string[5]



# word = ["python"]
# if word < 28 :

# end = word[29] + "*"
# start = word[0] + "*"

# input_string = "perpendicular"

# while True:
#     substring = input("What are you looking for? ")
#     if substring in input_string:
#         print("Found it")
#     else:
#         print("Not found")



word = input("Word: ")
character = input("Character: ")
while True:
    if len(word) == 0:
        break
    print(word)
    character = word[0]
    print(character)
    word = word[1:]

