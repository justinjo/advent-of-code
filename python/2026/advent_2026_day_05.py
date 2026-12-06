import itertools


def append(val: int, a: int) -> int:
    return val * 10 + a
    

def multiply(val: int, a: int) -> int:
    return val * a


def divide(val: int, a: int) -> int:
    return val // a


def replace(val: int, a: int, b: int) -> int:
    return int(str(val).replace(str(a), str(b)))


def octal(val: int) -> int:
    return int(oct(val)[2:])


def backspace(val: int) -> int:
    return val // 10


def press_button(val: int, button: str, limit: bool = False) -> int:
    res = 0
    if len(button.split("*")) > 1:
        res = multiply(val, int(button[2:-1]))
    elif len(button.split("/")) > 1:
        res = divide(val, int(button[2:-1]))
    elif len(button.split("->")) > 1:
        a, b = button.split("->")
        res = replace(val, int(a[1:]), int(b[:-1]))
    elif button == "[oct]":
        res = octal(val)
    elif button == "[bksp]":
        res = backspace(val)
    else:
        res = append(val, int(button[1:-1]))

    if limit and res > 9999:
        res = val

    return res


def part_one(input_arr: list[str]) -> int:
    buttons = input_arr[0].split(" ")
    res = set([0])

    for presses in range(1,4):
        for p in itertools.product(buttons, repeat=presses):
            val = 0
            for button in p:
                val = press_button(val, button)
            res.add(val)
            
    return sum(res)


def part_two(input_arr: list[str]) -> int:
    buttons = input_arr[0].split(" ")
    res = set([0])
    curr_res = res.copy()
    
    while curr_res:
        curr_res = set()

        for b in buttons:
            for r in res:
                val = press_button(r, b, True)
                if val in res:
                    continue
                curr_res.add(val)
        res.update(curr_res)

    return sum(res)


input_arr: list[str] = open("advent_2026_day_05.txt").read().splitlines()

print("Advent of Code 2026 - Day 05")
print(f"Part One: {part_one(input_arr)}")
print(f"Part Two: {part_two(input_arr)}")
