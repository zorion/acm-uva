WAYPOINTS = "roygbv"
WAYPOS = {c: i for i, c in enumerate(WAYPOINTS)}
WAYLEN = len(WAYPOINTS)


def solve(data):
    squares = 0
    for x, y in get_left_tops(data):
        for vy in range(0, len(data)):
            for vx in range(1, len(data[0])):
                # square (x,y) (x+vx, y+vy) (x-vy, y+vx) (x+vx-vy, y+vx+vy)
                if not is_ok(data, x + vx, y + vy):
                    continue
                if not is_ok(data, x - vy, y + vx):
                    continue
                if not is_ok(data, x + vx - vy, y + vx + vy):
                    continue
                squares += 1
    return squares


def get_left_tops(data):
    for j, line in enumerate(data):
        for i, ch in enumerate(line):
            if ch == "#":
                yield ((i, j))


def is_ok(data, x, y):
    if x < 0:
        return False
    if y < 0:
        return False
    if x >= len(data[0]):
        return False
    if y >= len(data):
        return False
    return data[y][x] == "#"


# Assert the samples
assert (
    _r := solve(
        [
            "#.###",
            ".##.#",
            "##.##",
            ".#.#.",
            ".##.#",
        ]
    )
) == 5, f"{_r} != 5"
assert (
    _r := solve(
        [
            "#.#.#",
            ".....",
            "#.#.#",
            ".....",
            "#.#.#",
        ]
    )
) == 6, _r
assert (_r := solve(["#######"] * 7)) == 196, _r
del _r
print("asserts ok")


def print_result(result):
    print(result)


def read_data():
    data = []
    while True:
        try:
            line = input()
        except Exception:
            break
        if not line:
            break
        data.append(line)
    return data


def main():
    data = read_data()
    result = solve(data)
    print_result(result)


if __name__ == "__main__":
    main()
