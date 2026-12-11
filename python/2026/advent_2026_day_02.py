from collections import Counter

WAYPOINTS = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

def part_one(input_arr: list[str]) -> int:
    program = input_arr[0]
    distance = 0
    pointer = 'r'
    
    for p in program:
        index = WAYPOINTS[p]
        current_index = WAYPOINTS[pointer]
        if index > current_index:
            distance += index - current_index
        else:
            distance += index - current_index + len(WAYPOINTS)
        pointer = p
        
    return distance


def part_two(input_arr: list[str]) -> int:
    program = input_arr[0]
    counter = Counter(program)
    sequence = ['r', 'v', 'b', 'g', 'y', 'o']
    distance = 0
    pointer = 'r'

    for s in sequence:
        if counter[s]:
            index = WAYPOINTS[s]
            current_index = WAYPOINTS[pointer]
            if index > current_index:
                distance += index - current_index
            else:
                distance += index - current_index + len(WAYPOINTS)
            distance += (counter[s] - 1) * len(WAYPOINTS)
            pointer = s
        
    return distance


input_arr: list[str] = open("advent_2026_day_02.txt").read().splitlines()

print("Advent of Code 2026 - Day 02")
print(f"Part One: {part_one(input_arr)}")
print(f"Part Two: {part_two(input_arr)}")
