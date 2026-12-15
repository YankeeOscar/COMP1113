numbers = []

for i in range(6):
    n = int(input("Enter an integer: "))
    numbers.append(n)

target = int(input("Enter a number to search for: "))

count = 0
for n in numbers:
    if n == target:
        count = count + 1

print("The number", target, "appears", count, "times in the list.")