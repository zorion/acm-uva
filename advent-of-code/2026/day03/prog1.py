WAYPOINTS = "roygbv"
WAYPOS = {c: i for i, c in enumerate(WAYPOINTS)}
WAYLEN = len(WAYPOINTS)


def solve(data):
    squares = 0
    for x, y in get_left_tops(data):
        for j in get_v(x, y, data):
            for i in get_h(x, y, data):
                if i - x != j - y:
                    # Not square
                    continue
                if data[j][i] == "#":
                    squares += 1
    return squares


def get_left_tops(data):
    for j, line in enumerate(data):
        for i, ch in enumerate(line):
            if ch == "#":
                yield ((i, j))


def get_h(x, y, data):
    return (x[0] for x in _get_all(x, y, 1, 0, data))


def get_v(x, y, data):
    return (x[1] for x in _get_all(x, y, 0, 1, data))


def _get_all(x, y, vx, vy, data):
    i, j = x, y
    while j < len(data) - 1 and i < len(data[0]) - 1:
        i += vx
        j += vy
        if data[j][i] == "#":
            yield ((i, j))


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
) == 1, f"{_r} != 1"
assert (
    _r := solve(
        [
            ".##..",
            ".##.#",
            ".....",
            "#.##.",
            "..##.",
        ]
    )
) == 2, _r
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
) == 5, _r
assert (_r := solve(["#####"] * 5)) == 30, _r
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
