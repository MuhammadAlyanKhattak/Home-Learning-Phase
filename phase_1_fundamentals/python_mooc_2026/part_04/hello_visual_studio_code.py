# Write your solution here


while True :
    user_input = (input("Editor:")).lower()
    if user_input == "emacs" or  user_input == "vim"  or user_input == "atom" :
        print("not good")
    elif user_input == "word"  or user_input == "notepad":
        print("awful")
    elif user_input == "visual studio code":
        print("an excellent choice!")
        break


