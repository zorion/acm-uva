def solve(data):
    problem = parse_input(data)
    tbl = get_total_square(problem)
    # Pretty print de square
    print("\n".join(",".join(x) for x in tbl))
    x1 = find_element(tbl, "1")
    x2 = find_element(tbl, "2")
    x3 = find_element(tbl, "3")
    try:
        # my.in
        result = find_element(tbl, "2026")
        result = fix_good(result, x1, x2, x3, len(tbl))
    except Exception:
        # sample.in
        result = find_element(tbl, "7")
        result = fix_sample(result, x1, x2, x3, len(tbl))

    return result


def find_element(square, id):
    for j, line in enumerate(square):
        for i, x in enumerate(line):
            if x == id:
                print(f"Found {id} in ({i}, {j})")
                return (i, j)
    raise ValueError(f"id {id} not found")


def fix_sample(target, x1, x2, x3, size):
    return _fix(target, x1, (11, 20), x2, (10, 22), x3, (12, 20), size)


def fix_good(target, x1, x2, x3, size):
    return _fix(target, x1, (47, 30), x2, (29, 59), x3, (56, 35), size)


def _fix(target, x1, pos1, x2, pos2, x3, pos3, size):
    for rot in range(4):
        for inv in range(2):
            y1 = get_rotation(x1, rot, inv, size)
            y2 = get_rotation(x2, rot, inv, size)
            y3 = get_rotation(x3, rot, inv, size)
            origin = get_origin(y1, pos1)
            if origin != get_origin(y2, pos2):
                continue
            if origin != get_origin(y3, pos3):
                continue
            new_target = get_rotation(target, rot, inv, size)
            print(
                f"Found good orientation, so {target} goes to {new_target}"
                f" (Rotate {360 - 90 * rot} and invert={bool(inv)}),"
                f" and we need to apply {origin}"
            )
            result = apply_origin(new_target, origin)
    return result


def get_origin(x, p):
    return (p[0] - x[0], p[1] - x[1])


def apply_origin(x, p):
    return (x[0] + p[0], x[1] + p[1])


def get_rotation(x, rot, inv, size):
    # Move the center of the sqare to zero
    midpoint = (size) // 2  # It is int((size-1) / 2)
    y = (x[0] - midpoint, x[1] - midpoint)
    while rot > 0:
        # Rotate clockwise centered to (0,0)
        y = (y[1], -y[0])
        rot -= 1

    # recenter the square to its original position
    y = (y[0] + midpoint, y[1] + midpoint)
    if inv == 1:
        # Invert
        y = (y[1], y[0])
    return y


def get_total_square(graph):
    # Get a vertex
    for node, edges in graph.items():
        if len(edges) == 2:
            # vertex
            break
    square = make_first_line(node, edges, graph)
    while did_add_a_line(square, graph):
        pass
    return square


def make_first_line(node, edges, graph):
    assert len(edges) == 2
    for e in edges:
        assert len(graph[e]) == 3
    next_edge = e
    square = [[node]]
    prev_edge = node
    while len(graph[next_edge]) == 3:
        square[0].append(next_edge)
        options = [v for v in graph[next_edge] if len(graph[v]) < 4]
        assert len(options) == 2, options
        for n in options:
            if n != prev_edge:
                prev_edge = next_edge
                next_edge = n
                break
        else:
            raise ValueError(f"{prev_edge} not in {options} (from {next_edge})")
    assert len(graph[next_edge]) == 2
    square[0].append(next_edge)
    return square


def did_add_a_line(square, graph):
    prev = len(square) - 1
    node = square[prev][0]
    if len(graph[node]) == 2 and prev > 0:
        # Finished
        return False
    options = {v for v in graph[node]}  # Clone the set
    options.remove(square[prev][1])
    if prev > 0:
        options.remove(square[prev - 1][0])
    assert len(options) == 1, options
    new_line = create_new_nonedge_line(options.pop(), square[prev], graph)
    square.append(new_line)
    return True


def create_new_nonedge_line(node, prev_line, graph):
    newline = [node]
    i = 0
    prev_node = None
    next_node = node
    options = graph[node] - {prev_node, prev_line[i]}
    while options:
        prev_node = next_node
        # this only works for the square's non edges
        next_node = next(v for v in options if v in graph[prev_line[i + 1]])
        newline.append(next_node)
        i += 1
        if i + 1 >= len(prev_line):
            break
        options = graph[next_node] - {prev_node, prev_line[i]}

    return newline


def parse_input(data):
    result = {}
    for line in data:
        a, bs = parse_line(line)
        if a not in result:
            result[a] = set()
        for b in bs:
            if b not in result:
                result[b] = set()
            result[a].add(b)
            result[b].add(a)
    return result


def parse_line(line: str):
    a, rest = line.split("-", 1)
    bs = rest.split(",")
    return a, bs


def print_result(result):
    print(result)


def read_data():
    data = []
    while True:
        try:
            line = input()
        except EOFError:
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
