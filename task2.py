# Task 2: Centered Number Pyramid Pattern

# taking number of rows from the user
rows = int(input("Enter how many rows you want: "))

# outer loop handles each row
for i in range(1, rows + 1):

    # printing spaces before numbers
    for space in range(rows - i):
        print(" ", end="")

    # printing numbers in increasing order
    for num in range(1, i + 1):
        print(num, end="")

    # printing numbers in decreasing order
    for num in range(i - 1, 0, -1):
        print(num, end="")

    # moving to the next line after each row
    print()
