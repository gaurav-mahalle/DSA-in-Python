numbers = [2, 7, 4, 5, 3, 8, 1]
target = 9
visited = set()

for num in numbers:
    complement = target - num
    if complement in visited:
        print(num, complement)
    else:
        visited.add(num)

    

