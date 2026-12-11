class Node:
    def __init__(self, name: str) -> None:
        self.name = name
        self.x = None
        self.y = None
        self.neighbors = set()


def maybe_add_node(
    nodes: dict[str, Node],
    name: str,
) -> None:
    if name not in nodes:
        nodes[name] = Node(name)


def line_to_node(
    line: str,
    nodes: dict[str, Node],
) -> None:
    l = line.split(" is at ")
    if len(l) > 1:
        loc = l[0]
        x, y = l[1].split(",")
        maybe_add_node(nodes, loc)
        nodes[loc].x = int(x)
        nodes[loc].y = int(y)
        return

    l = line.split(" is between ")
    if len(l) > 1:
        loc = l[0]
        a, b = l[1].split(" and ")
        maybe_add_node(nodes, loc)
        maybe_add_node(nodes, a)
        maybe_add_node(nodes, b)
        nodes[loc].neighbors.update([a, b])
        nodes[a].neighbors.update([loc, b])
        nodes[b].neighbors.update([loc, a])
        return

    loc, rel = line.split(" is ")
    coord, a = rel.split(" from ")
    maybe_add_node(nodes, loc)
    maybe_add_node(nodes, a)
    nodes[loc].neighbors.add(a)
    nodes[a].neighbors.add(loc)

def process_line(
    line: str,
    plot: dict[str, tuple[int, int]],
    queue: list[str],
) -> None:
    l = line.split(" is at ")
    if len(l) > 1:
        loc = l[0]
        x, y = l[1].split(",")
        plot[loc] = (int(x), int(y))
        return

    l = line.split(" is between ")
    if len(l) > 1:
        loc = l[0]
        a, b = l[1].split(" and ")
        if a in plot and b in plot:
            plot[loc] = (
                abs((plot[a][0] + plot[b][0]) / 2),
                abs((plot[a][1] + plot[b][1]) / 2)
            )
        else:
            queue.extend([loc, a, b])
        return

    loc, rel = line.split(" is ")
    coord, a = rel.split(" from ")
    if a in plot:
        x, y = coord.split(",")
        plot[loc] = (
            plot[a][0] + int(x),
            plot[a][1] + int(y)
        )
    else:
        queue.extend([loc, a])


def part_one(input_arr: list[str]) -> int:
    graph = {}
    for l in input_arr:
        loc = l.split(" is")[0]
        graph[loc] = l

    plot = {}
    target = "SHOVEL"
    queue = [target]
    while queue:
        node = queue.pop()
        inst = graph[node]
        process_line(inst, plot, queue)

    x, y = plot[target]
    return f"{int(x)},{int(y)}"


def part_two(input_arr: list[str]) -> int:
    target = "X"
    nodes = {}
    for l in input_arr:
        line_to_node(l, nodes)
    # for _, node in nodes.items():
    #     print(node.neighbors)

    graph = {}
    for l in input_arr:
        loc = l.split(" is")[0]
        graph[loc] = l

    plot = {}
    queue = [target]
    while queue:
        node = queue.pop()
        inst = graph[node]
        process_line(inst, plot, queue)

    x, y = plot[target]
    return f"{int(x)},{int(y)}"


input_arr: list[str] = open("advent_2026_day_07.txt").read().splitlines()

print("Advent of Code 2026 - Day 07")
print(f"Part One: {part_one(input_arr)}")
print(f"Part Two: {part_two(input_arr)}")
