numbers = [4, 2, 7, 4, 3, 2, 8, 7, 9, 4]
freq = {}

for num in numbers:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1

for num in freq:
    if freq[num] > 1:
        print(num)