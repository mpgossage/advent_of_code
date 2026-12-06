"""
day04 Not really sure what to think on this one.
Ended up with recursive generator.
Still failed part A (algol broke and returned 0).

Part B makes my cry. I very much doubt my algol will cope with that, but lets try.
(first version doesn't work on the test data, let alone the main data)
Spotted a possible improvment, so here we go.
(cannot help wonder if there is a divide an conquor solution for this)
Realised that the answer to the test has 10 ?'s in it, thats 6 ** 10 ~= 60 Million options
still going to be two slow.

Got a better solution, but it broken the python recursion limit! (its only 1000)
For a 20,000 code, this is an issue.
So I updated the limit and it worked (in ~17 seconds)
"""

import sys
import pytest
from helpers import load_lines
from time import perf_counter

COLOURS = "roygbv"
ANY_COL = "?"


def barcode_matches(code, target):
    "returns if code matches target. Target can have ? in it"
    # duplicate code until its at least as long as target
    while len(code) < len(target):
        code += code
    for idx, val in enumerate(target):
        if code[idx] != val and val != "?":
            return False
    return True


def generate_possible_codes(base):

    ## a recursive generator!!!
    if base == "":
        yield ""
        return

    # I wonder if I can recursive generate?
    start, rest = base[0], base[1:]

    if start == ANY_COL:
        for c in COLOURS:
            for r in generate_possible_codes(rest):
                yield c + r
    else:
        for r in generate_possible_codes(rest):
            yield start + r


def barcode_cost(code):
    # trying a brute force: just start with the first few letters of the target
    start_time = perf_counter()
    total = 0

    for i in range(1, len(code) + 1):
        possible = code[:i]
        # need to do all the permutations of of the ?'s
        for c in generate_possible_codes(possible):
            if barcode_matches(c, code):
                return i
            total += 1
        elapsed = perf_counter() - start_time
        # print(f"{i}/{len(code)} {total} {elapsed:.3f} s")

    ## error, shouldn't get here
    print(f"Unable to get answer for {code}")
    return 0


def possible_rep_match(possible, code):
    # returns if possible could be replicated and match code
    #  skips actually duplicating the string
    lnp = len(possible)
    for idx, val in enumerate(code):
        p = possible[idx % lnp]
        if val == ANY_COL or p == ANY_COL:
            continue
        if val != p:
            return False
    return True


def a_code_matches(seed, code):
    """
    given the seed "??r" and the code "?rrb??"
    can I fill in all of the unknowns in seed and replicate it to match code ?

    Rather than try every option, just replace the first version ? and see if could fit.
    If it doesn't we dont need to look further.
    turning "??r" to "r?r" it could never match "?rrb??" so we don't need to consider the next char
    """
    # all unknowns are filled, this must match
    if ANY_COL not in seed:
        return possible_rep_match(seed, code)

    # replace first ?
    idx = seed.index(ANY_COL)
    pre, post = seed[:idx], seed[idx + 1 :]
    for c in COLOURS:
        new_seed = pre + c + post
        # if new_seed could match, replace another letter recursively
        if possible_rep_match(new_seed, code):
            if a_code_matches(new_seed, code):
                return True

    return False


def barcode_cost2(code):
    """getting a bit smarter with my estimation.
    Given:      rro???g?g
    r repeated: rrrrrrrrr clearly will not match
    rr rep      rrorrorro also will not
    rro?        rro?rro?rro? will not match, so we do not even need to check all possible values for ?
    So this is optimisation 1
    Optimisation 2 is we don't need to replicate the possible, we can be smarter with our matching
    """
    print(f"calculating barcode cost for code of len {len(code)}")
    start_time = perf_counter()
    total = 0

    for i in range(1, len(code) + 1):
        possible = code[:i]
        # if it might fit
        if possible_rep_match(possible, code):
            # recursively check
            if a_code_matches(possible, code):
                return i
        elapsed = perf_counter() - start_time
        # print(f"barcode_cost2 {i}/{len(code)} {total} {elapsed:.3f} s")

    ## error, shouldn't get here
    print(f"Unable to get answer for {code}")
    return 0


def day04a(fname):
    total = 0
    for l in load_lines(fname):
        total += barcode_cost(l)
    return total


def day04b(fname):
    code = "".join(load_lines(fname))
    return barcode_cost2(code)


################################################################
if __name__ == "__main__":
    # increased the limit to allow it to work
    sys.setrecursionlimit(10000)
    print("sys.getrecursionlimit()", sys.getrecursionlimit())
    print("day04a", day04a("input04.txt"))
    print("day04b-test", day04b("test04b.txt"))
    print("day04b", day04b("input04.txt"))


################################################################


def test_generate_possible_codes():
    # for simple string is just as-is
    arr = [c for c in generate_possible_codes("rgb")]
    assert arr == ["rgb"]
    # for single ? it could be anything
    arr = [c for c in generate_possible_codes("?")]
    assert len(arr) == 6
    assert "r" in arr
    assert "o" in arr
    assert "y" in arr
    assert "g" in arr
    assert "b" in arr
    assert "v" in arr
    # ?v will replace ? with any item
    assert set(c for c in generate_possible_codes("?v")) == set(
        "rv ov yv gv bv vv".split()
    )
    # same for v? will replace ? with any item
    assert set(c for c in generate_possible_codes("v?")) == set(
        "vr vo vy vg vb vv".split()
    )
    # same for ?v? is a lot of choices
    assert set(c for c in generate_possible_codes("?v?")) == set(
        "rvr rvo rvy rvg rvb rvv ovr ovo ovy ovg ovb ovv yvr yvo yvy yvg yvb yvv gvr gvo gvy gvg gvb gvv bvr bvo bvy bvg bvb bvv vvr vvo vvy vvg vvb vvv".split()
    )


def test_barcode_matches():
    assert barcode_matches("rgb", "rgbrgbrgbr")
    assert barcode_matches("rg", "rgbrgbrgbr") == False
    assert barcode_matches("ovyvo", "o??v???y")
    assert barcode_matches("bvbg", "??bg?v??")
    assert barcode_matches("b", "??b?????")
    assert barcode_matches("a", "???????")
    assert barcode_matches("b", "???????")
    assert barcode_matches("c", "???????")
    # using the exact items from test04.txt
    assert barcode_matches("rgb", "rgbrgbrgbr")
    assert barcode_matches("vr", "?rv")
    # testing for data from input04.txt
    assert barcode_matches("ryooovg", "ry?o?vg")


def test_barcode_cost():
    lines = load_lines("test04.txt")
    assert barcode_cost(lines[0]) == 3
    assert barcode_cost(lines[1]) == 2
    assert barcode_cost(lines[2]) == 5
    assert barcode_cost(lines[3]) == 4
    assert barcode_cost(lines[4]) == 1
    assert barcode_cost(lines[5]) == 1
    # testing for data from input04.txt
    assert barcode_cost("ry?o?vg") == 7


def test_day04a():
    assert day04a("test04.txt") == 16


def test_a_code_matches():
    assert a_code_matches("?", "roy") == False
    assert a_code_matches("??", "roy") == False
    assert a_code_matches("???", "roy") == True
    assert a_code_matches("r", "roy") == False
    assert a_code_matches("r?", "roy") == False
    assert a_code_matches("r?", "ror") == True
    assert a_code_matches("r??", "roy") == True
    assert a_code_matches("?o", "ror") == True
    assert a_code_matches("?o", "roy") == False
    assert a_code_matches("??r", "?rrb??") == True


def test_barcode_cost2():
    # should get same answers as barcode_cost()
    lines = load_lines("test04.txt")
    assert barcode_cost2(lines[0]) == 3
    assert barcode_cost2(lines[1]) == 2
    assert barcode_cost2(lines[2]) == 5
    assert barcode_cost2(lines[3]) == 4
    assert barcode_cost2(lines[4]) == 1
    assert barcode_cost2(lines[5]) == 1


def test_day04b():
    assert day04b("test04b.txt") == 16
