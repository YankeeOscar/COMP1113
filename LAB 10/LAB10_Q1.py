row = int(input("Enter row: "))
colm = int(input("Enter column: "))
for i in range(1, row + 1):
    for j in range(1, colm + 1):
        print(j, end=" ")
    print()
