n = int(input("Enter a positive integer: "))

for i in range(1, n + 1):
    factorial = 1
    for j in range(1, i + 1):
        factorial = factorial * j
    print("Factorial of", i, "is", factorial)