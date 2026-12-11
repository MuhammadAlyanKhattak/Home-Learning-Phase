# Programming Exercise: Factorial
# University of Helsinki Python MOOC
#
# Task:
# Loop asking for an integer: if <= 0, print "Thanks and bye!" and stop;
# otherwise print "The factorial of the number <n> is <factorial>".
#
# Sample output:
# 3  -> The factorial of the number 3 is 6
# 4  -> The factorial of the number 4 is 24
# -1 -> Thanks and bye!
# 1  -> The factorial of the number 1 is 1
# 0  -> Thanks and bye!

#Thought process :
# its all a loop until the person write 0 or less than it .






#Solution :

# making variable that increase by +1 until it reaches the desired multiplication level

while True:
     user_input = int(input("Please type in a number: "))
     if user_input <= 0 :
      break
     m_count = 0
     answer = 1
     while m_count < user_input and user_input > 0:
        m_count = m_count + 1
        answer = answer * m_count
     if answer >=  1 :
        print(f"The factorial of the number {user_input} is {answer} ")


print("Thanks and bye!")

