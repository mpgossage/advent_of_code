"""
day06 looks interesting.
Looks like a graph, so can probably be solved by some kind of dijkstra.

using the defaultdict to create a multimap.

Don't like part B, it needs me to think about rotations & reflections 
"""

import pytest
from helpers import load_lines
from collections import defaultdict
from time import perf_counter


def load_graph(fname):
    "returns multimap of nodes"
    graph = defaultdict(list)
    for l in load_lines(fname):
        arr = l.split("-")
        node = int(arr[0])
        connects = [int(v) for v in arr[1].split(',')]
        for c in connects:
            graph[node].append(c)
            graph[c].append(node)
    return graph

def find_middle(graph):
    "returns the middle node"
    # this works by finding the corners & giving them a score 0 and then BFS the rest of the map.

    big_num = 10* len(graph)

    # step 1 find the corners
    corners=[]
    for k,v in graph.items():
        if len(v)==2:
            corners.append(k)
    scores = {}
    for c in corners:
        scores[c]=0

    # the BFS
    todo=corners
    while todo:
        t = todo.pop()
        new_score = scores[t] + 1
        for adjacent in graph[t]:
            adj_score = scores.get(adjacent, big_num)
            if new_score < adj_score:
                scores[adjacent] = new_score
                todo.append(adjacent)
    
    # find the highest value
    node_and_score = max(scores.items(), key = lambda kvp: kvp[1])
    return node_and_score[0]


def day06a(fname):
    graph = load_graph(fname)
    return find_middle(graph)

def day06b(fname):
    return 0


################################################################
if __name__ == "__main__":
    print("day06a", day06a("input06.txt"))
    print("day06b", day06b("input06.txt"))


################################################################


def test_load_graph():
    graph = load_graph("test06.txt")
    assert len(graph)==9
    # the middle has 4 links
    assert len(graph.get(6))==4
    # the corners have 2
    assert len(graph.get(4))==2
    assert len(graph.get(2))==2
    assert len(graph.get(3))==2
    assert len(graph.get(7))==2

def test_find_middle():
    graph = load_graph("test06.txt")
    assert find_middle(graph) == 6

def test_day06a():
    assert day06a("test06.txt") == 6
