numbers = [4, 2, 4, 3, 2, 4, 5, 3, 2]

# count = 0
freq ={}

for k in numbers:
    if k in freq:
        freq[k] += 1
    else:
        freq[k] = 1

for num in freq:
    if freq[num] == 2:
        print(num)