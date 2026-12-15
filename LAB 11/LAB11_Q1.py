numbers = []

for i in range(5):
    n = float(input("Enter a number: "))
    numbers.append(n)

total = 0
for n in numbers:
    total = total + n
average = total / 5

count = 0
for n in numbers:
    if n > average:
        count = count + 1

print("The average is", average)
print("Numbers greater than the average:", count)