numbers = [10, 15, 20, 25, 30, 35, 40]
countEven = 0
sumOfEven = 0

for num in numbers:
    if num % 2 == 0:
        countEven += 1
        sumOfEven += num

print("Total even numbers: ", countEven)
print("Total sumOfEven: ", sumOfEven)
