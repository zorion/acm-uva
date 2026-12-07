WAYPOINTS = "roygbv"
WAYPOS = {c: i for i, c in enumerate(WAYPOINTS)}
WAYLEN = len(WAYPOINTS)


def solve(data):
    pos = 0
    for ch in data:
        pos = next_position(pos, ch)
    return pos


def next_position(pos, ch):
    ch_pos = WAYPOS[ch]
    cur_pos = pos % WAYLEN
    if ch_pos > cur_pos:
        return pos + (ch_pos - cur_pos)
    # we need one loop
    return pos + (ch_pos + WAYLEN - cur_pos)


# Assert the samples
assert (_r := solve("obbvb")) == 16, f"{_r} != 16"
assert (_r := solve("roygbv")) == 11, _r
assert (_r := solve("vbgyor")) == 30, _r
assert (_r := solve("vvvvvv")) == 35, _r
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
