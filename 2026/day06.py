"""
day06 looks interesting.
Looks like a graph, so can probably be solved by some kind of dijkstra.

using the defaultdict to create a multimap.

Don't like part B, it needs me to think about rotations & reflections.
But I also need to 
Rather than solve from first principles, I went searching an found that I needed an affine fitting routine.
So found a python implementation (see helpers.py) and added the test functions here.
Then I realised I had to use BFS to estimate the locations which was another layer of trouble.
"""

import pytest
from pytest import approx
from helpers import Affine_Fit
from helpers import load_lines
from collections import defaultdict
from time import perf_counter


def load_graph(fname):
    "returns multimap of nodes"
    graph = defaultdict(list)
    for l in load_lines(fname):
        arr = l.split("-")
        node = int(arr[0])
        connects = [int(v) for v in arr[1].split(",")]
        for c in connects:
            graph[node].append(c)
            graph[c].append(node)
    return graph


def bfs_from_corners(graph):
    "finds the corner squares, gives them a value of zero and then returns a map of all scores"

    big_num = 10 * len(graph)

    # find the corners
    corners = []
    for k, v in graph.items():
        if len(v) == 2:
            corners.append(k)
    scores = {}
    for c in corners:
        scores[c] = 0

    # the BFS
    todo = corners
    while todo:
        t = todo.pop()
        new_score = scores[t] + 1
        for adjacent in graph[t]:
            adj_score = scores.get(adjacent, big_num)
            if new_score < adj_score:
                scores[adjacent] = new_score
                todo.append(adjacent)

    return scores


def find_middle(graph):
    "returns the middle node"
    # this works by finding the corners & giving them a score 0 and then BFS the rest of the map.

    scores = bfs_from_corners(graph)

    # find the highest value
    node_and_score = max(scores.items(), key=lambda kvp: kvp[1])
    return node_and_score[0]


def assign_locations_to_nodes(graph):
    "given a graph of nodes gives each one a location"
    # find the corners
    corners = []
    for k, v in graph.items():
        if len(v) == 2:
            corners.append(k)

    # so here we go:
    # we pick one corner and assign it (0,0)
    # its two edges are (0,1) and (1,0), it doesn't matter which
    # for the (0,1) node: it has 3 neighbours
    # * the (0,0) node (which we knew) about
    # * a node which is adjacent to both the (0,1) and the (1,0) which must be (1,1)
    # * a node which is adjacent to (0,1) and nothing else which is known, so it must be (0,2)
    top_left = corners[0]
    locations = {top_left: (0, 0)}
    # another BFS
    todo = [top_left]
    while todo:
        # print(f"todo: {todo}")
        # has to be pop from front as we need this in order
        node = todo.pop(0)
        locx, locy = locations[node]
        # foreach neighbours:
        for adj in graph[node]:
            if adj in locations:
                continue
            # get list of neighbours with known locations
            neighbours = []
            for a in graph[adj]:
                if a in locations:
                    neighbours.append(locations[a])
            # print(f"n {node}:{locations[node]} have adjacent {adj} who has neighbours {neighbours}")
            if len(neighbours) == 1:
                # adjacent to me only, its either left or down
                left_loc = (locx + 1, locy)
                if left_loc not in locations.values():
                    locations[adj] = left_loc
                else:
                    locations[adj] = (locx, locy + 1)
                # print(f"add {adj}:{locations[adj]}")
                todo.append(adj)
            if len(neighbours) == 2:
                # adjacent to 2, so its going to use the two coords
                loc0x, loc0y = neighbours[0]
                loc1x, loc1y = neighbours[1]
                todo.append(adj)
                locations[adj] = (max(loc0x, loc1x), max(loc0y, loc1y))
                # print(f"add {adj}:{locations[adj]}")

    # print(locations)
    return locations


def align_grid_and_find_loc(locations, align_pts, target_idx):
    "given locations and align points, align the locations and return location target"
    from_pt = []
    to_pt = []
    for idx, loc in align_pts.items():
        from_pt.append(locations[idx])
        to_pt.append(loc)
    trn = Affine_Fit(from_pt, to_pt)
    tgt_loc = locations[target_idx]
    return trn.Transform(tgt_loc)


def day06a(fname):
    graph = load_graph(fname)
    return find_middle(graph)


def day06b(fname):
    graph = load_graph(fname)
    locs = assign_locations_to_nodes(graph)
    align_pts = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    target = 2026
    # note this will have slight rounding errors
    return align_grid_and_find_loc(locs, align_pts, target)


################################################################
if __name__ == "__main__":
    print("day06a", day06a("input06.txt"))
    print("day06b", day06b("input06.txt"))


################################################################


def test_load_graph():
    graph = load_graph("test06.txt")
    assert len(graph) == 9
    # the middle has 4 links
    assert len(graph.get(6)) == 4
    # the corners have 2
    assert len(graph.get(4)) == 2
    assert len(graph.get(2)) == 2
    assert len(graph.get(3)) == 2
    assert len(graph.get(7)) == 2


def test_find_middle():
    graph = load_graph("test06.txt")
    assert find_middle(graph) == 6


def test_day06a():
    assert day06a("test06.txt") == 6


def test_affine_fit():
    from_pt = ((1, 1), (1, 2), (2, 2), (2, 1))  # a 1x1 rectangle
    to_pt = (
        (4, 4),
        (6, 6),
        (8, 4),
        (6, 2),
    )  # scaled x 2, rotated 45 degrees and translated
    trn = Affine_Fit(from_pt, to_pt)

    err = 0.0
    for i in range(len(from_pt)):
        fp = from_pt[i]
        tp = to_pt[i]
        t = trn.Transform(fp)
        assert t == approx(tp)
        print("%s => %s ~= %s" % (fp, tuple(t), tp))
        # accumulate fitting error
        err += ((tp[0] - t[0]) ** 2 + (tp[1] - t[1]) ** 2) ** 0.5
    assert abs(err) < 0.1


def test_assign_locations_to_nodes():
    graph = load_graph("test06.txt")
    locs = assign_locations_to_nodes(graph)
    assert len(locs) == 9
    #  its known that the first corner is 7
    assert locs[7] == (0, 0)
    assert locs[6] == (1, 1)
    assert locs[4] == (2, 2)


def test_align_grid_and_find_loc():
    graph = load_graph("test06.txt")
    locs = assign_locations_to_nodes(graph)
    loc = align_grid_and_find_loc(locs, {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7)
    assert loc == approx((12, 22))
