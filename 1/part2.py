# O(n) time complexity

arr = []

with open("data.txt") as f:
    for line in f:
        arr.append(line.strip())

tempDict = {}

for i in arr:
    if i in tempDict:
        tempDict[i] += 1
    else:
        tempDict[i] = 1

sortedTempDict = [
    item
    for item in sorted(tempDict.items(), key=lambda item: item[1], reverse=False) # Just reverse the sort
]

print(int(sortedTempDict[0][0]) * int(sortedTempDict[1][0]) * int(sortedTempDict[2][0]))