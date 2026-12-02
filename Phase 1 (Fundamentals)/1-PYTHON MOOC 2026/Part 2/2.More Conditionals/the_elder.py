# Programming Exercise: The elder
# University of Helsinki Python MOOC
#
# Task:
# Ask for the names and ages of two people, then print who is older ("The elder is <name>"),
# or "<name1> and <name2> are the same age" if equal.
#
# Sample output:
# Alan (26), Ada (27) -> The elder is Ada
# Bill (1), Jean (1) -> Bill and Jean are the same age

#Solution = 


# ! 1st person :
print("Person 1:")
name_first_person = input("Name:")
age_first_person = int(input("Age:"))


# !2nd Person :
print("Person 2:")
name_second_person = input("Name:")
age_second_person = int(input("Age:"))

# ! who is elder ? =
# if person a > b = person a is older , if person b > a person b is elder and if both are equal they equal these are the only 3 scenerios i can think of + i dont have to tell the younger only elder so :
if age_first_person > age_second_person:
    print(f"The elder is {name_first_person}")
elif age_second_person > age_first_person:
    print(f"The elder is {name_second_person}")
else:
    print(f"{name_first_person} and {name_second_person} are the same age")


    