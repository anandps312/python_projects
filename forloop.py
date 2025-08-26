# loop practive:

row = int(input("Enter the number of rows: "))
# Print a right-angled triangle pattern of stars    

for i in range(1, row + 1):
    for j in range(i, row + 1 ):
        print("*", end="")
        for n in range(j, row+1):
            print("0", end="")
        print('^') 
    print()       # Move to the next line after printing stars