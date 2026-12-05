import sys
import re
from itertools import product, chain
from collections import deque


input = open(sys.argv[1], "r", encoding="utf-8").read().strip()
buttons_str = input.split()

patterns = {
    r"\[(\d+)\]": "a",
    r"\[\*(\d+)\]": "m",
    r"\[/(\d+)\]": "d",
    r"\[(\d+)->(\d+)\]": "r",
    r"\[oct\]": "o",
    r"\[bksp\]": "b"
}


def str_to_button(s):
    for pattern, cmd in patterns.items():
        if match := re.search(pattern, s):
            return (cmd, *map(int, match.groups()))

buttons = [str_to_button(s) for s in buttons_str]
print(buttons)


def press_button(x, button):
    match button:
        case ("a", n):
            return x*10+n
        case ("m", n):
            return x*n
        case ("d", n):
            return x//n
        case ("r", a, b):
            return int(str(x).replace(str(a), str(b)))
        case ("o",):
            return int(format(x, 'o'))
        case ("b",):
            return x//10


def all_possible_numbers(buttons, n_max_presses=None, max_digits=4):
    max_num = 10**max_digits-1
    numbers = {0}

    queue = deque()
    for btn in buttons:
        queue.append((0, btn, 1))

    while queue:
        (x, btn, p) = queue.popleft()
        y = press_button(x, btn)
        if y > max_num:
            y = x

        if n_max_presses is not None or y not in numbers:
            numbers.add(y)
            if n_max_presses is None or p < n_max_presses:
                for btn in buttons:
                    queue.append((y, btn, p+1))

    return numbers

print(sum(all_possible_numbers(buttons, 3)))
print(sum(all_possible_numbers(buttons)))

