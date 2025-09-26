def pattern(n):
    num = 1 + n * 2  # Total number of rows and columns
    y = n * 3  # Used to calculate the diagonal from the center to the bottom right

    for i in range(num):
        for j in range(num):
            
            if i == n and j == n:
                print("*", end="")
                
            elif (i + j == n) or (j - i == n):
                print("+", end="")
            elif (i - j == n) or (i + j == y):
            	print("-", end = " ")
                
            else:
                print(" ", end="")
        print()
    
    # Print the bottom row of stars
    #for j in range(num):
        #print("*", end="")
    #print()

n = int(input("Enter the num: "))
pattern(n)




























