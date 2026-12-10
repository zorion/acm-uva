def solve(data):
    problem = parse_input(data)
    tbl = get_partial_rectangle(problem)
    # y = (len(tbl) + 1) // 2
    x = (len(tbl[0])) // 2
    y = len(tbl) - 1
    result = tbl[y][x]

    return result


def get_partial_rectangle(graph):
    # Get a vertex
    for node, edges in graph.items():
        if len(edges) == 2:
            # vertex
            break
    rectangle = make_first_line(node, edges, graph)
    half_rectangle_height = len(graph) / len(rectangle[0]) / 2
    while did_add_a_line(rectangle, graph):
        if len(rectangle) > half_rectangle_height:
            # we don't need more than half rectangle
            break
    return rectangle


def make_first_line(node, edges, graph):
    assert len(edges) == 2
    for e in edges:
        assert len(graph[e]) == 3
    next_edge = e
    rectangle = [[node]]
    prev_edge = node
    while len(graph[next_edge]) == 3:
        rectangle[0].append(next_edge)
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
    rectangle[0].append(next_edge)
    return rectangle


def did_add_a_line(rectangle, graph):
    prev = len(rectangle) - 1
    node = rectangle[prev][0]
    if len(graph[node]) == 2 and prev > 0:
        # Finished
        return False
    options = {v for v in graph[node]}  # Clone the set
    options.remove(rectangle[prev][1])
    if prev > 0:
        options.remove(rectangle[prev - 1][0])
    assert len(options) == 1, options
    new_line = create_new_nonedge_line(options.pop(), rectangle[prev], graph)
    rectangle.append(new_line)
    return True


def create_new_nonedge_line(node, prev_line, graph):
    newline = [node]
    i = 0
    prev_node = None
    next_node = node
    options = graph[node] - {prev_node, prev_line[i]}
    while options:
        prev_node = next_node
        # this only works for the rectangle's non edges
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
