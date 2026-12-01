"""
day01 lets get started.
"""

import pytest
from helpers import load_int_lines


def data_to_freq(data):
    freq = {}
    for v in data:
        old = freq.get(v, 0)
        freq[v] = old + 1
    return freq


def day01a(fname):
    freq = data_to_freq(load_int_lines(fname))

    result = 1
    for _ in range(3):
        largest, _ = max(freq.items(), key=lambda kvp: kvp[1])
        result *= largest
        del freq[largest]

    return result


def day01b(fname):
    freq = data_to_freq(load_int_lines(fname))

    result = 1
    for _ in range(3):
        largest, _ = min(freq.items(), key=lambda kvp: kvp[1])
        result *= largest
        del freq[largest]

    return result


################################################################
if __name__ == "__main__":
    print("day01a", day01a("input01.txt"))
    print("day01b", day01b("input01.txt"))

################################################################


def test_load_int_lines():
    arr = load_int_lines("test01.txt")
    assert len(arr) == 21
    assert arr[0] == 57
    assert arr[-1] == 76


def test_day01a():
    assert day01a("test01.txt") == 186276


def test_day01b():
    assert day01b("test01.txt") == 193050
