numbers = [0, 1, 0, 3, 12, 0, 5]
position = 0

for num in numbers:
    if num != 0:
        numbers[position] = num
        position += 1

while position < len(numbers):
    numbers[position] = 0
    position += 1
        

print(numbers)
    
