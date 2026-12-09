from itertools import product, chain
data = []

with open("data.txt") as f:
    for line in f:
        for i in line.split(" "):
            data.append(str(i.strip("[]")))

print(data)


def simIns(insArr, initVal):
    currentValue = initVal

    for ins in insArr:
        # Handles backspace
        if ins == "bksp":
            if len(currentValue) != 1:
                currentValue = currentValue[:-1]

        # Handles the octal operator
        if ins == "oct":
            currentValue = f"{str(oct(int(currentValue)))[2:]}" # converts to octal string
    
        # Handles the [n] instructions
        if ins.isdigit() and currentValue == "0":
            currentValue = str(ins)
        elif ins.isdigit():
            currentValue += f"{ins}"

        # Handles the [*n] or [/n] instructions
        if ins[0] == "*":
            currentValue = int(currentValue) * int(ins[1:])
        if ins[0] == "/":
            currentValue = int(int(currentValue) / int(ins[1:]))

        # Handles the convertion ins [n1->n2]
        if ins.find("->") != -1:
            toConv = ins.split("->")
            
            currentValue = currentValue.replace(str(toConv[0]), str(toConv[1]))

        # Force into string
        currentValue = str(currentValue)

    return int(currentValue)


allCombinations = list(chain(product(data, repeat=3), product(data, repeat=2)))

print(allCombinations)

finVals = []

for insSet in allCombinations:
    if str(insSet[0]).isdigit:
        finVals.append(simIns(insSet, "0"))
    

finVals = list(set(finVals))
finVals.sort()

print(finVals)
finNums = 0

for i in finVals:
    finNums += i

print(finNums)