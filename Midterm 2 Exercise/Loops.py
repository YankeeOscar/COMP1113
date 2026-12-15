print("=" * 50)
print("   PYTHON NESTED LOOPS - EXERCISE EXPLORER")
print("=" * 50)
print("This Python file explains the details covered in the PDFs")
print("and restates the arguments in other words.")
print("-" * 50)
print("  1  ->  First example (nested loops)")
print("  2  ->  Second example")
print("=" * 50)

input_num = int(input("Enter an exercise number: "))
print() #space

if input_num == 1:
    print("First example:")
    for i in range(1, 5):
        for j in range(1, 5):
            print(i, j)

    """
    As you can see in the terminal, for every value of i, the inner j loop runs
    until j = 4. From this we can infer a general rule: for nested loops, the total
    number of iterations equals the number of iterations of the outer loop
    multiplied by the number of iterations of the inner loop.

    Total iterations: 4 x 4 = 16
    """

elif input_num == 2:
    print("Second example:")

    for row in range(1, 5):
        for col in range(row):
            print("*", end=" ")
        print()

    """
    In this example, when the first loops starts the row = 1 then, the second loop gets in and 
    executes it self row as row times and then the print function will create a * table for the every row
    row num times..

    """

elif input_num == 3:
    print("Multipication Table")
    int_1 =int(input("Enter an integer (1): "))
    int_2 =int(input("Enter an integer (2): "))

    for row in range(int_1):
        for col in range(int_2):
            print(col*row, end="\t")
        print()
    """
    As you can see in the terminal, for every value of i, the inner loop runs and creates a multipication
    table for the every row row num times.. \t means you can place a space for each row num times.
    """

elif input_num == 4:
    print("Number Triangle")
    num_1 =int(input("Enter an integer (1): "))
    for i in range(1, 5):
        for j in range(1, i+1):
            print(j, end=" ")
        print()

elif input_num == 5:

    print("Number Line")
    row = 1
    while row <= 3:
        for i in range(1,6):
            print(i, end=" ")
        print()
        row += 1

elif input_num == 6:
    print("Multiplication Table")
    for j in range(1, 6):
        print(j, end=" ")
    print()
    print("-"*10)

    for i in range(1, 6):
        for j in range(1, 6):
            print(i*j, end=" ")
        print()

else:
    print("There is no such exercise.")