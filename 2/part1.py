mapString = ["r", "o", "y", "g", "b", "v"]
data = []

with open("data.txt") as f:
    for line in f:
        data = line.strip()
print(data)

pointer = 0
finCount = 0

for ins in data:
    count = 0
    while True:
        if pointer >= (len(mapString)):
            pointer = -1
        count += 1
        pointer += 1
        if pointer >= (len(mapString)):
            pointer = 0
        if mapString[pointer] == ins:
            finCount += count
            break
        else:
            print(mapString[pointer])
    
print(finCount)