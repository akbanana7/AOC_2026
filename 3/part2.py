from itertools import combinations

with open("data.txt") as f:
    grid = [line.strip() for line in f]

trees = {
    (x, y)
    for y, row in enumerate(grid)
    for x, cell in enumerate(row)
    if cell == "#"
}

squares = set()

for (x1, y1), (x2, y2) in combinations(trees, 2):
    dx = x2 - x1
    dy = y2 - y1

    for px, py in ((-dy, dx), (dy, -dx)):
        corners = (
            (x1, y1),
            (x2, y2),
            (x1 + px, y1 + py),
            (x2 + px, y2 + py),
        )

        if all(corner in trees for corner in corners):
            squares.add(tuple(sorted(corners)))

print(len(squares))