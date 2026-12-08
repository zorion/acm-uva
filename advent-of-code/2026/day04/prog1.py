WAYPOINTS = "roygbv"


def solve(data):
    result = 0
    for line in data:
        result += get_min_pattern(line)
    return result


def check_pattern(pattern, proposal):
    for i, x in enumerate(pattern):
        if x == "?":
            continue
        if proposal[i % len(proposal)] != x:
            return False
    return True


def get_min_pattern(pattern):
    i = 1
    while i <= len(pattern):
        print(pattern, i)
        for proposal in get_proposals(i):
            if check_pattern(pattern, proposal):
                return i
        i += 1
    raise ValueError("Can not fit")


def get_proposals(i):
    if i == 1:
        return [ch for ch in WAYPOINTS]
    result = []
    right_part = get_proposals(i - 1)
    for ch in WAYPOINTS:
        for rp in right_part:
            result.append(ch + rp)
    return result


# Assert the samples
assert (_r := get_min_pattern("rgbrgbrgb")) == 3, f"{_r} != 3"
assert (_r := get_min_pattern("?rv")) == 2, _r
assert (_r := get_min_pattern("o??v???y")) == 5, _r
assert (_r := get_min_pattern("??bg?v??")) == 4, _r
assert (_r := get_min_pattern("??b?????")) == 1, _r
assert (_r := get_min_pattern("???")) == 1, _r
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
