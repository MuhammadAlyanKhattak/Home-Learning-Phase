# Programming Exercise: A framed word
# University of Helsinki Python MOOC
#
# Task:
# Ask for a word and print it centered inside a 30-character wide "*" frame
# (either middle slot allowed if odd length).
#
# Sample output:
# "testing" -> centered inside a 30-char "*" border
# "python"  -> centered inside a 30-char "*" border
#Word: testing

# ******************************
# *          testing           *
# ******************************

#Solution :
# the space formula for one side is
# 30 - total space taken by the input (lets say  6 for python)
# = 24  divided by 2 = 12
# both side have 12 space after each other
# if its a odd number like 7
# 30 - 7 = 23
# 23 % 2 = 12.5 we round it to 13
# which side got 13 spaces ?
# the right side to the input
# so there must be a formula playing here which is doing math to print out stuff there can be only two condition its either a odd number or even in even both side have same amount of space and in odd the right one have more space if i am writing in eng we write from left to right maybe this is a hint to how can be * printed at last *   input *   only input is dynamic * is always placed at 1 and 30 no matter what as the task said  u can assume the input will always fit the frame meaning it cant be above 28 so meaning it have to be inside it thats why * and * can be hardcoded and inside the rest of 26 spaces can be left open space so if words = 28 u just break it  but the question is how do u make this all how can u print * and then all the spaces required if its 26 number no space and then on other side to and at tehnd print * if number less than 26 and then there is odd and even number too and its always changing position too both side * kinda there must be some calculation of math that is dynamic here some thing but i cant seem to grasp it

# how would i make it so that it do that ??? its like i cant hardcord the middle word but then is * dynamic dont think so its always at if index  we do  at    like for example i take a input =
# input = whatever used typed
# user typed python
# i can do word idk something like add character spaces until its 28 and then at index 0 and -1 place a *
# question is how i can add spaces to a  input until its 28 total character ???
# okay i can add spaces to it but now the probel
# even number is done but odd number is fucking up like
# we know we need one number less in the right side than left so we can continue let sid ebut give another condition in right side one before giving but what condition will let we know its a odd number
#we have to make ti somehow so in the end if its odd it wont give the end * making * on right smaller than left and making it correct
# hash_end = "*"
# hash_start = "*" and  (input("Word:"))
# This is a longer sentence.
#make two seperate loops for even odd number completely in odd number in first try u only add * at start not finish and then at second u add it this way it remain one less like we want at odd and in evne number its equal
word = input("Word:")

if  len(word) < 28 and len(word) % 2 != 0:
    word =  " "  + word


while  len(word) <  28 and  len(word) % 2 == 0 :
   word =  " " + word
   word = word + " "


if len(word) <= 30 :
    print("******************************")
    print("*" + word + "*")
    print("******************************")

    

# print("*************testing*************")
# # last_hash = word[-1]
# # firsthas = word[0]
# hash = "*"
# print(f"*         {word}         {hash}")
# # print(last_hash + word  + firsthas)
# print("******************************")



