def solve(data):
    result = dict()
    for d in data:
        result[d] = result.get(d, 0) + 1
    sorted_by_val = sorted(result.items(), key=lambda x: x[1])[:3]
    print(result)
    print(sorted_by_val)
    return [x[0] for x in sorted_by_val]


def print_result(result):
    res = 1
    for x in result:
        res *= x
    print(res)


def read_data():
    while True:
        try:
            line = input()
        except Exception:
            break
        if not line:
            break
        yield int(line)


def main():
    data = read_data()
    result = solve(data)
    print_result(result)


if __name__ == "__main__":
    main()
