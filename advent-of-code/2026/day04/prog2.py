WAYPOINTS = "roygbv"


def solve(data):
    result = 0
    line = "".join(data)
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
        for proposal in get_proposals(i, pattern):
            if check_pattern(pattern, proposal):
                return i
        i += 1
    raise ValueError("Can not fit")


def get_proposals(n, pattern):
    """Get some proposals of groups of n chars."""
    result = ""
    for i in range(n):
        options = set()
        j = i
        while j < len(pattern):
            if pattern[j] != "?":
                options.add(pattern[j])
            j += n
            if len(options) > 1:
                return []  # There are NO options for n chars
        if len(options) == 0:  # It is all "?"
            result += "r"
        else:
            assert len(options) == 1
            result += options.pop()
    return [result]


# Assert the samples
assert (_r := get_min_pattern("rgbrgbrgb")) == 3, f"{_r} != 3"
assert (_r := get_min_pattern("?rv")) == 2, _r
assert (_r := get_min_pattern("o??v???y")) == 5, _r
assert (_r := get_min_pattern("??bg?v??")) == 4, _r
assert (_r := get_min_pattern("??b?????")) == 1, _r
assert (_r := get_min_pattern("???")) == 1, _r
assert (
    _r := get_min_pattern(
        "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
    )
) == 16, _r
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
