import itertools

WAYPOINTS = "roygbv"
WAYPOS = {c: i for i, c in enumerate(WAYPOINTS)}
WAYLEN = len(WAYPOINTS)


def solve(data):
    result = 0
    for d in get_arrangements(data):
        aux = solve_arrangement(d)
        result = max(result, aux)
    return result


def old_get_arrangements(data):
    counter = count_letters(data)
    result = []
    for option in itertools.permutations(WAYPOINTS):
        aux = ""
        for c in option:
            aux += c * counter[c]
        result.append(aux)
    return result


def get_arrangements(data):
    counter = count_letters(data)
    result = []
    for option in ["rvbgyo"]:
        aux = ""
        for c in option:
            aux += c * counter[c]
        result.append(aux)
    return result


def solve_arrangement(data):
    pos = 0
    for ch in data:
        pos = next_position(pos, ch)
    return pos


def count_letters(data):
    counter = {ch: 0 for ch in WAYPOINTS}
    for ch in data:
        counter[ch] += 1
    return counter


def next_position(pos, ch):
    ch_pos = WAYPOS[ch]
    cur_pos = pos % WAYLEN
    if ch_pos > cur_pos:
        return pos + (ch_pos - cur_pos)
    # we need one loop
    return pos + (ch_pos + WAYLEN - cur_pos)


# Assert the samples
assert (_r := solve("obbvb")) == 25, f"{_r} != 25"
assert (_r := solve("vrvbvg")) == 33, _r
assert (_r := solve("groovyyoyo")) == 55, _r
assert (_r := solve("roygbvroygbvroygbv")) == 103, _r
del _r


def print_result(result):
    print(result)


def read_data():
    return input()


def main():
    data = read_data()
    result = solve(data)
    print_result(result)


if __name__ == "__main__":
    main()
