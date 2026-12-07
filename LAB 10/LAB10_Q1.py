rows = int(input("Enter the number of rows: "))
columns = int(input("Enter the number of columns: "))

for i in range(rows):
    for j in range(1, columns + 1):
        print(j, end=" ")
    print()