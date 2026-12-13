numbers = [1, 2, 3, 5, 6, 7]
curntEleSum = 0

for num in numbers:
    curntEleSum += num

sumOfFirstSevenNo = 0
n = 7
sumOfFirstSevenNo = int(n*(n+1)/2)

missingEle = sumOfFirstSevenNo - curntEleSum
print(missingEle)