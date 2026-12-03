data = []
with open("data.txt") as f:
    for line in f:
        data.append(list(line.strip()))

squares = 0

for y in range(len(data)):
    for x in range(len(data[y])):
        for i in range(1, len(line)):
            try:
                current = data[y][x]
                top_right = data[y][x+i]
                down_left = data[y+i][x]
                bottom_right = data[y+i][x+i]
                if current == "#" and top_right == "#" and down_left == "#" and bottom_right == "#":
                    squares += 1
            except IndexError:
                pass

print(squares)