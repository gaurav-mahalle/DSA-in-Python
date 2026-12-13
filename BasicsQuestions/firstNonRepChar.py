text = "Programming"

dic = {}

for ch in text:
    if ch in dic:
        dic[ch]  += 1
    else:
        dic[ch] = 1

for ch in text:
    if dic[ch] == 1:
        print(ch)
        break