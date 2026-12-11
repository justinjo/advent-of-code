from collections import defaultdict, deque

def add_light(instr: str, graph: defaultdict[str, list[int]]) -> None:
    src, dst = instr.split("-")
    dst_arr = dst.split(",")
    for d in dst_arr:
        graph[d].append(src)
        graph[src].append(d)


def construct_graph(input_arr: list[str]) -> defaultdict[str, list[int]]:
    graph = defaultdict(list)
    for line in input_arr:
        add_light(line, graph)
    return graph


def plot_graph(
    graph: defaultdict[str, list[int]],
    rotate: bool = False,
) -> defaultdict[str, tuple[int, int]]:
    corner = ""
    plot = defaultdict()
    queue = deque()
    for key, val in graph.items():
        if len(val) == 2: # get corners first
            corner = key

    plot[corner] = (0, 0)
    if rotate:
        col_1 = graph[corner][1]
        row_1 = graph[corner][0]
        plot[col_1] = (0, 1)
        plot[row_1] = (1, 1)
    else:
        col_1 = graph[corner][0]
        row_1 = graph[corner][1]
        plot[col_1] = (0, 1)
        plot[row_1] = (1, 0)
    for p in graph[col_1] + graph[row_1]:
        if p not in plot:
            queue.append(p)

    while queue:
        point = queue.popleft()
        if point in plot:
            continue
        neighbors = graph[point]
        next_points = []
        row = -1
        col = -1
        for n in neighbors:
            if n not in plot:
                next_points.append(n)
                continue
            r, c = plot[n]
            row = max(row, r + 1)
            col = max(col, c + 1)
        plot[point] = (row, col)
        queue.extend(next_points)

    return plot


# returns -1 if rotations don't match (aka needs a mirror)
def clockwise_rotations(
    plot: defaultdict[str, tuple[int, int]],
    point: str,
    row: int,
    col: int,
    side: int,
) -> int:
    rotations = 0
    rotated_coords = [(row, col)]
    while len(rotated_coords) < 4:  # generate 4 rotations
        r = col
        c = abs(side - row)
        rotated_coords.append((r, c))
        row, col = r, c

    for r, c in rotated_coords:
        if plot[point] == (r, c):
            return rotations
        rotations += 1

    return -1


def part_one(input_arr: list[str]) -> int:
    graph = construct_graph(input_arr)
    queue = deque()
    for key, val in graph.items():
        if len(val) == 2: # get corners first
            queue.append(key)

    nodes = len(graph)
    visited = set()
    last_visited = ""
    while len(visited) < nodes:
        node = queue.popleft()
        if node in visited:
            continue
        visited.add(node)
        queue.extend(graph[node])
        last_visisted = node
    return node


# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.
def part_two(input_arr: list[str]) -> int:
    graph = construct_graph(input_arr)
    plot = plot_graph(graph)
    side = max([p for p in plot.values()])[0]
    rot = clockwise_rotations(plot, "1", 47, 30, side)
    print(rot)
    if rot == -1:
        plot = plot_graph(graph, True)
        rot = clockwise_rotations(plot, "1", 47, 30, side)
        print(rot)


input_arr: list[str] = open("advent_2026_day_06.txt").read().splitlines()

print("Advent of Code 2026 - Day 06")
print(f"Part One: {part_one(input_arr)}")
print(f"Part Two: {part_two(input_arr)}")
