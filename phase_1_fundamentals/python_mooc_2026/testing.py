#  IMPORTANT before reading RED STEPS read the gray comments below :
# some parts will have subpart we cant giv every small step a  seperate part  it will be represented as 5.1 , 5.2 meaning subpart 1 of part 5 etc
#  So there are three functions that are here :
# so if a step comment include // it mean i am talking to myself about things i may not know not the step itself
#  lets see what each does
#  It is explained in Steps which are red comments or comments with ! at start
# for things i notice while analyzing the code will be in green like step 6 realization :
# when i say step i literally mean i think the code will be executed in that step by step execution way .
def input_from_user(how_many: int): # ! Step 2 : the value from bottom Step 1 comes here for Step 2 to do calculation on it which is 5 .
    print(f"Please type in {how_many} numbers:") # ! Step 3 : it then tell to write 5 numbers reffering to (how_many) =  5
    numbers = [] # ! Step  4 = a list is made

    for i in range(how_many):  #! (range(stop)) Step 5 : for i in range(how_many) make us loop 5  times
        number = int(input(f"Number {i+1}: ")) #! 5.1 = we made a variable that is a input which is adding +1  it is adding as the loop go so first one say Number 1 then 2 then 3
        numbers.append(number) #! 5.2 number goes into numbers list

    return numbers #! 5.3 = so this is what the value fo function will be a list its executed after the loop

def print_result(numbers: list):
    print("The numbers are: ")
    for number in numbers:
        print(number)

def analyze(numbers: list): #! Step 7 : it is suggeesting the code its a list  // yeah because we got list from the first function called this then mean we shared the function first value into second function thus as the heading of the course suggest passing data from one function to another this is what i mean si that is it we shared valus from one function to another
    # // A BIG QUESTION : does inputs only take the value of return list or does it execute teh function again which give the same value anyway we know what it did
    mean = sum(numbers) / len(numbers) #! 7.1 : we are getting a mean now // math again we will see
    return f"There are altogether {len(numbers)} numbers, the mean is {mean}, the smallest is {min(numbers)} and the greatest is {max(numbers)}" # ! 7.2 = so now we got numbers from function 1 which wasa a list we got mean from here and also len from this function and also min and max

# the "main function" using these functions
inputs = input_from_user(5) #! Step 1 :  inputs  =  input_from_user_at(how_many) , which causes the function to execute at the top .
print_result(inputs) #! Step 1.1  : it prints return the numbers list
analysis_result = analyze(inputs) #! Step 6  : as with Step 1 now Step 6  is assigning a function into a variable which is again 5 // tho is is weird because inputs will also execute inside analyze the whole function again that is input_from_user i think that is how idk we share values of variables ?
print(analysis_result) #! Step 6.1 : this print above variable which u can see in Step 6 what it is


# For now steps end at 7.1 some things ar enot clear beside i think i understand the problem this was explained by me from scratch without a debugger tool which tells the value of each step and whats going one once i use it + understand the math etc i think i was able to understan this all by myself from scratch as i hav enever did this kinda problem ever bcz it require passing value so i explained it without ever solving it


# --- From: inputs = input_from_user(5) ---
# Please type in 5 numbers:          # input_from_user -> print(f"Please type in {how_many} numbers:")  (how_many = 5)
# Number 1: 10                      # loop i=0 -> input("Number 1: ") -> int() -> numbers.append(10)
# Number 2: 34                      # loop i=1 -> input("Number 2: ") -> int() -> numbers.append(34)
# Number 3: -32                     # loop i=2 -> input("Number 3: ") -> int() -> numbers.append(-32)
# Number 4: 99                      # loop i=3 -> input("Number 4: ") -> int() -> numbers.append(99)
# Number 5: -53                     # loop i=4 -> input("Number 5: ") -> int() -> numbers.append(-53)
#                                     # input_from_user -> return numbers  (inputs is now [10, 34, -32, 99, -53])

# --- From: print_result(inputs) ---
# The numbers are:                  # print_result -> print("The numbers are: ")  (runs once before the loop)
# 10                                # print_result -> for number in numbers: print(number)  (number = 10)
# 34                                # print_result -> for number in numbers: print(number)  (number = 34)
# -32                               # print_result -> for number in numbers: print(number)  (number = -32)
# 99                                # print_result -> for number in numbers: print(number)  (number = 99)
# -53                               # print_result -> for number in numbers: print(number)  (number = -53)

# --- From: analysis_result = analyze(inputs) -> print(analysis_result) ---
# There are altogether 5 numbers, the mean is 11.6, the smallest is -53 and the greatest is 99
#   ^ Built by analyze's return f-string using inputs:
#     len(numbers) -> 5
#     mean = sum(numbers) / len(numbers) -> 58 / 5 -> 11.6
#     min(numbers) -> -53
#     max(numbers) -> 99
#   ^ Returned into analysis_result, then printed by main's print(analysis_result)
