"""
day03 Wow, this looks interesting.
Part B has me head scratching, I can see the pattern, but can I encode that pattern?
"""

import pytest
from helpers import load_lines
from time import perf_counter

TREE = "#"


def count_square_trees(grid):
    result = 0
    w, h = len(grid[0]), len(grid)
    # not a quad loop as it must be a square
    max_sz = min(w, h)
    for x1 in range(w - 1):
        for y1 in range(h - 1):
            for sz in range(1, max_sz):
                x2, y2 = x1 + sz, y1 + sz
                if x2 >= w or y2 >= h:
                    continue
                if (
                    grid[y1][x1] == TREE
                    and grid[y1][x2] == TREE
                    and grid[y2][x1] == TREE
                    and grid[y2][x2] == TREE
                ):
                    result += 1
    return result


def count_rot_trees(grid):
    """so this is hard, lets explain:
    .#...
    ....#
    .....
    #....
    ...#.
    for this grid, the top/left tree (x,y) is (0,1)
    the next tree is dx,dy (3,1) away.
    This gives the 4 points as:
    (x,y) (x+dx,y+dy) (x-dy,y+dx) (x-dy+dx,y+dx+dy)
    So we now have a 4 variable loop

    This works on smaller tests. But takes almost 10 minutes to solve the actual task, small optimisation brought down to 90 seconds
    """
    result = 0
    w, h = len(grid[0]), len(grid)
    max_sz = min(w, h)

    is_tree = lambda x, y: 0 <= x < w and 0 <= y < h and grid[y][x] == TREE

    start_time = perf_counter()
    for x in range(w - 1):
        for y in range(h - 1):
            for dx in range(1, max_sz):  # note: ths 1.. is important
                for dy in range(max_sz):
                    # this sanity check of obvious limits speeds the code by a large factor
                    # it spots obvious out of bounds issues, though not all issues
                    if x - dy < 0 or y + dx + dy >= h:
                        continue
                    if (
                        is_tree(x, y)
                        and is_tree(x + dx, y + dy)
                        and is_tree(x - dy, y + dx)
                        and is_tree(x - dy + dx, y + dx + dy)
                    ):
                        result += 1
        elapsed = perf_counter() - start_time
        print(f"{x+1}/{w} in {elapsed:.3f} s")
    return result


def day03a(fname):
    return count_square_trees(load_lines(fname))


def day03b(fname):
    return count_rot_trees(load_lines(fname))


################################################################
if __name__ == "__main__":
    print("day03a", day03a("input03.txt"))
    print("day03b", day03b("input03.txt"))

################################################################


def string_to_grid(strng):
    arr = [l.strip() for l in strng.split("\n")]
    return [l for l in arr if len(l) > 0]


def test_count_square_trees1():
    assert (
        count_square_trees(
            string_to_grid(
                """
    #...#
    .....
    .....
    .....
    #...#
    """
            )
        )
        == 1
    )

    assert (
        count_square_trees(
            string_to_grid(
                """
    .#..#
    .....
    .....
    .#..#
    .....
    """
            )
        )
        == 1
    )

    assert (
        count_square_trees(
            string_to_grid(
                """
    .....
    .....
    .##..
    .##..
    .....
    """
            )
        )
        == 1
    )

    assert (
        count_square_trees(
            string_to_grid(
                """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
    """
            )
        )
        == 1
    )


def test_count_square_trees2():
    assert (
        count_square_trees(
            string_to_grid(
                """
    #..#
    .##.
    .##.
    #..#
    """
            )
        )
        == 2
    )

    assert (
        count_square_trees(
            string_to_grid(
                """
    #...#
    .....
    ..#.#
    .....
    #.#.#
    """
            )
        )
        == 2
    )

    assert (
        count_square_trees(
            string_to_grid(
                """
    #...#..
    .......
    ..#...#
    .......
    #...#..
    .......
    ..#...#    
    """
            )
        )
        == 2
    )

    assert (
        count_square_trees(
            string_to_grid(
                """
    .##..
    .##.#
    .....
    #.##.
    ..##.
    """
            )
        )
        == 2
    )


def test_count_square_trees3():
    assert (
        count_square_trees(
            string_to_grid(
                """
    #.#.#
    .....
    #.#.#
    .....
    #.#.#
    """
            )
        )
        == 5
    )

    assert (
        count_square_trees(
            string_to_grid(
                """
    #####
    #####
    #####
    #####
    #####    
    """
            )
        )
        == 30
    )


def test_count_rot_trees():
    assert (
        count_rot_trees(
            string_to_grid(
                """
    #...#
    .....
    .....
    .....
    #...#
    """
            )
        )
        == 1
    )

    assert (
        count_rot_trees(
            string_to_grid(
                """
    .#...
    ....#
    .....
    #....
    ...#.
    """
            )
        )
        == 1
    )

    assert (
        count_rot_trees(
            string_to_grid(
                """
    ..#..
    .....
    #...#
    .....
    ..#..
    """
            )
        )
        == 1
    )

    assert (
        count_rot_trees(
            string_to_grid(
                """
    ....#..
    .......
    #......
    .......
    ......#
    .......
    ..#....    
    """
            )
        )
        == 1
    )


def test_count_rot_trees2():
    assert (
        count_rot_trees(
            string_to_grid(
                """
    #..#..#
    .......
    .......
    #..#..#
    .......
    .......
    #..#..#
    """
            )
        )
        == 6
    )

    assert (
        count_rot_trees(
            string_to_grid(
                """
    ..#....
    ....#..
    .#....#
    ...#...
    #....#.
    ..#....
    ....#..
    """
            )
        )
        == 6
    )


def test_count_rot_trees3():
    assert (
        count_rot_trees(
            string_to_grid(
                """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
    """
            )
        )
        == 5
    )

    assert (
        count_rot_trees(
            string_to_grid(
                """
    #######
    #######
    #######
    #######
    #######
    #######
    #######
    """
            )
        )
        == 196
    )
