mapString = ["r", "o", "y", "g", "b", "v"]


def rearrangedDistance(program):
    remaining = {color: program.count(color) for color in mapString}
    if sum(remaining.values()) != len(program):
        raise ValueError("Program contains an unknown color")

    pointer = 0
    totalDistance = 0

    for _ in program:
        for distance in range(len(mapString), 0, -1):
            destination = (pointer + distance) % len(mapString)
            color = mapString[destination]
            if remaining[color] > 0:
                remaining[color] -= 1
                totalDistance += distance
                pointer = destination
                break

    return totalDistance


if __name__ == "__main__":
    with open("data.txt") as f:
        data = "".join(line.strip() for line in f)

    print(rearrangedDistance(data))
