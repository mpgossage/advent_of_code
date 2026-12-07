"""
day05 Every day is getting more WTF. And today is no exception.
Turned out to be very simple, just writing a little ALU, not complex thinking at all.
Part B looked a lot like my usual BFS code
"""

import pytest
from helpers import load_file
from time import perf_counter


def load_buttons(fname):
    arr = [t.strip("[]") for t in load_file(fname).split(" ")]
    return arr


def apply_button(register, button):
    "applys button to register & returns the answer"

    if button[0] == "*":
        val = int(button[1:])
        return val * register
    if button[0] == "/":
        val = int(button[1:])
        return register // val
    if len(button) == 4 and button[1] == "-" and button[2] == ">":
        f, t = button[0], button[3]
        sreg = str(register).replace(f, t)
        return int(sreg)
    if button == "oct":
        reg = oct(register).replace("0o", "")
        return int(reg)
    if button == "bksp":
        return register // 10

    # numeric:
    val = int(button)
    return 10 * register + val


def day05a(fname):
    buttons = load_buttons(fname)
    results = set()
    # brute force:
    for a in buttons:
        for b in buttons:
            for c in buttons:
                val = 0
                val = apply_button(val, a)
                val = apply_button(val, b)
                val = apply_button(val, c)
                results.add(val)
    return sum(results)


def day05b(fname):
    buttons = load_buttons(fname)
    done = set()
    todo = [0]
    # slightly different trick this time:
    # we apply each button press to all of todo, then we check if we have reached all values
    while todo:
        t = todo.pop()
        for b in buttons:
            v = apply_button(t, b)
            if v > 9999 or v in done:
                continue
            done.add(v)
            if v not in todo:
                todo.append(v)
    return sum(done)


################################################################
if __name__ == "__main__":
    print("day05a", day05a("input05.txt"))
    print("day05b", day05b("input05.txt"))


################################################################


def test_load_buttons():
    arr = load_buttons("test05.txt")
    print(arr)
    assert len(arr) == 6
    assert arr[0] == "9"
    assert arr[1] == "*9"
    assert arr == "9 *9 /2 1->9 oct bksp".split()


def test_apply_button():
    assert apply_button(0, "9") == 9
    assert apply_button(9, "9") == 99
    assert apply_button(99, "9") == 999

    assert apply_button(0, "*9") == 0
    assert apply_button(1, "*9") == 9
    assert apply_button(9, "*9") == 81

    assert apply_button(0, "/9") == 0
    assert apply_button(118, "/7") == 16
    assert apply_button(16, "/7") == 2

    assert apply_button(101, "1->8") == 808
    assert apply_button(0, "0->8") == 8

    assert apply_button(123, "oct") == 173
    assert apply_button(173, "oct") == 255

    assert apply_button(26, "bksp") == 2
    assert apply_button(2, "bksp") == 0
    assert apply_button(0, "bksp") == 0


def test_day05a():
    assert day05a("test05.txt") == 4268


def test_day05b():
    assert day05b("test05.txt") == 35332647
