# Programming Exercise: A rectangle of hashes
# University of Helsinki Python MOOC
#
# Task:
# Ask for width and height integers and print a rectangle of "#" characters
# with that width and number of rows.
#
# Sample output:
# Width: 10, Height: 3 -> 3 rows of ##########


#Solution :
width = int(input("Width: "))
height = int(input("Height: "))
while height > 0:
    print("#"* width )
    height = height - 1




