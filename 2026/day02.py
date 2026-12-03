"""
day02 Looks simple enough.
I was wondering about a thousand mile versionof part A for part B, but this is much more interesting.
"""

import pytest
from helpers import load_file

ROUTE = "roygbv"


def traverse(start, goal):
    "assuming we are at char `start` and wish to get to char `goal` how many steps must we move?"
    delta = ROUTE.index(goal) - ROUTE.index(start)
    if delta <= 0:
        delta += len(ROUTE)
    return delta


def traverse_str(path):
    "gets the value of a whole path"
    result = 0
    current = "r"
    for p in path:
        result += traverse(current, p)
        current = p
    return result


def long_traverse(path):
    "returns dist & new path"
    # count the letters
    letters = {}
    for r in ROUTE:
        val = path.count(r)
        if val > 0:
            letters[r] = val

    result = 0
    current = "r"
    newstr = ""
    while letters:
        # basic logic, our best option will always be to pick the same
        if current in letters:
            result += len(ROUTE) * letters[current]
            newstr += current * letters[current]
            del letters[current]
            continue
        # brute force to find the best option
        choice = max(letters.keys(), key=lambda x: traverse(current, x))
        result += traverse(current, choice)
        current = choice
        newstr += current
        if letters[current] <= 1:
            del letters[current]
        else:
            letters[current] -= 1

    return result, newstr


def day02a(fname):
    return traverse_str(load_file(fname))


def day02b(fname):
    score, _ = long_traverse(load_file(fname))
    return score


################################################################
if __name__ == "__main__":
    print("day02a", day02a("input02.txt"))
    print("day02b", day02b("input02.txt"))

################################################################


def test_traverse():
    assert traverse("r", "o") == 1
    assert traverse("o", "b") == 3
    assert traverse("b", "b") == 6
    assert traverse("b", "v") == 1


def test_traverse_str():
    assert traverse_str("obbvb") == 16
    assert traverse_str("roygbv") == 11
    assert traverse_str("vbgyor") == 30
    assert traverse_str("vvvvvv") == 35


def test_long_traverse():
    assert long_traverse("rybryb") == (32, "rrbbyy")
    assert long_traverse("vrvbvg") == (33, "rvvvbg")
    assert long_traverse("groovyyoyo")[0] == 55
    assert long_traverse("roygbvroygbvroygbv")[0] == 103
