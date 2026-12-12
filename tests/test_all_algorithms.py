"""Properties that all seven algorithms must satisfy."""
import pytest

from algorithms.A_star import a_star
from algorithms.BFS import bfs
from algorithms.DFS import dfs
from algorithms.DLS import dls
from algorithms.Greedy_BFS import greedy_bfs
from algorithms.IDS import ids
from algorithms.UCS import ucs


def zero_heuristic(graph):
    return {node: 0 for node in graph}


# Every algorithm adapted to the same signature: search(graph, start, goal)
ALGORITHMS = {
    "bfs": bfs,
    "ucs": ucs,
    "dfs": dfs,
    "dls": lambda g, s, t: dls(g, s, t, len(g)),
    "ids": ids,
    "greedy": lambda g, s, t: greedy_bfs(g, s, t, zero_heuristic(g)),
    "a_star": lambda g, s, t: a_star(g, s, t, zero_heuristic(g)),
}


@pytest.fixture(params=ALGORITHMS.values(), ids=ALGORITHMS.keys())
def search(request):
    return request.param


def test_returns_a_valid_path(search, preloaded):
    graph, start, goal, _ = preloaded

    path, explored = search(graph, start, goal)

    assert path[0] == start and path[-1] == goal
    assert len(path) == len(set(path))  # no repeated nodes
    for node, next_node in zip(path, path[1:]):
        assert next_node in [neighbor for neighbor, _ in graph[node]]
    assert explored[0] == start and explored[-1] == goal


def test_start_is_the_goal(search):
    graph = {"S": [("A", 1)], "A": []}

    assert search(graph, "S", "S") == (["S"], ["S"])


def test_unreachable_goal_in_a_cyclic_graph(search):
    graph = {"S": [("A", 1)], "A": [("S", 1)], "G": []}

    path, explored = search(graph, "S", "G")

    assert path is None
    assert "G" not in explored


def test_edges_are_directed(search):
    graph = {"S": [], "G": [("S", 1)]}

    path, _ = search(graph, "S", "G")

    assert path is None
