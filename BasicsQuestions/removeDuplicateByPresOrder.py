numbers = [4, 2, 4, 3, 2, 5, 3, 6]

visited = set()

for i in numbers:
    if i not in visited:
        print(i)
        visited.add(i)
