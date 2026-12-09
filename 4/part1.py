def simulate(insStr, currentData):
    pass

data = []

with open("data.txt") as f:
    for line in f:
        data.append(line)
print(data)

for barcode in data:
    finInsStr = ""
    