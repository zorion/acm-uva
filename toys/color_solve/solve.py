DEBUG = False


def move_color(
    source: list[int], target: list[int], cap: int = 4, force=False
) -> None | int:
    assert id(source) != id(target), "Same tube in move_color."
    if len(target) >= cap:
        # target full -> not moved
        return None
    if not source:
        # source empty -> not moved
        return None
    if not target:
        # target empty -> move one
        target.append(source.pop())
        return target[-1]
    if target[-1] == source[-1] or force:
        # compatible colors or force -> move one
        target.append(source.pop())
        return target[-1]
    # Colors are not compatible:
    return None


def print_puzzle(puzzle: list[list[int]], cap: int = 4):
    for i, tube in enumerate(puzzle):
        print(f"{i:02d}:[", end="")
        for i in range(cap):
            print(f"{tube[i]:02d} " if i < len(tube) else "   ", end="")
        print("]")


def hash_puzzle(puzzle: list[list[int]]) -> int:
    return hash(tuple(map(tuple, puzzle)))


def is_fixed_puzzle(puzzle: list[list[int]]):
    def check_tube(t):
        return len(set(t)) < 2

    return all(check_tube(t) for t in puzzle)


def solve_puzzle(
    puzzle: list[list[int]],
    cap: int = 4,
    solutions: str = "",
    visited: dict[int, str] | None = None,
) -> str | None:
    if is_fixed_puzzle(puzzle):
        return solutions
    visited = visited or {hash_puzzle(puzzle): solutions}
    if DEBUG:
        print("=====")
        print(hash_puzzle(puzzle))
        print_puzzle(puzzle)
        print(visited)
    for i, tube1 in enumerate(puzzle):
        for j, tube2 in enumerate(puzzle):
            moved = 0
            if DEBUG:
                print(f"trying moving {i} to {j}")
            if i == j:
                # Do not move from a tube to itself.
                continue
            same_color = True
            last_color = None
            while same_color:
                if (
                    color := move_color(tube1, tube2, cap=cap, force=False)
                ) is not None:
                    moved += 1
                    same_color = last_color is None or color == last_color
                    last_color = color
                    new_hash = hash_puzzle(puzzle)
                    new_sol = solutions + f"({tube2[-1]}){i}->{j}, "
                    if new_hash not in visited or len(new_sol) < len(visited[new_hash]):
                        visited[new_hash] = new_sol  # Avoid cycles.
                        # Backtrack
                        if fixed := solve_puzzle(puzzle, cap, new_sol, visited):
                            return fixed
                else:
                    same_color = False
            # Undo the move (force the move, even if the colors don't fit)
            while moved > 0:
                moved -= 1
                ok = move_color(tube2, tube1, cap=cap, force=True)
                assert ok, f"The undo movement failed, {tube2}->{tube1}"
    return None  # No solution


print("test")
assert (
    (err := solve_puzzle([[0, 0, 1, 1], [1, 0, 1, 0], [], []]))
    == "(1)0->2, (1)0->2, (0)0->3, (0)0->3, (0)1->0, (0)0->3, (1)1->0, (1)0->2, (0)1->0, "
), err
print("test ok")
print(
    solve_puzzle(
        [
            [5, 4, 10, 9],
            [6, 2, 8, 10],
            [10, 5, 6, 2],
            [5, 4, 9, 8],
            [3, 3, 3, 6],
            [3, 1, 1, 1],
            [2, 8, 7, 7],
            [8, 1, 9, 6],
            [10, 7, 2, 9],
            [5, 4, 4, 7],
            [],
            [],
        ]
    )
)
