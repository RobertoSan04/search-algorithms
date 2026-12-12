"""BFS, UCS, DFS, DLS and IDS."""
import pytest

from algorithms.BFS import bfs
from algorithms.DFS import dfs
from algorithms.DLS import _dls, dls
from algorithms.IDS import ids
from algorithms.UCS import ucs

# The direct edge is expensive, the two-step route is cheap
DIRECT_VS_CHEAP = {"S": [("A", 1), ("G", 100)], "A": [("G", 1)], "G": []}


def test_bfs_on_the_example_graph(preloaded, path_cost):
    graph, start, goal, _ = preloaded

    path, explored = bfs(graph, start, goal)

    assert path == ["S", "A", "C", "G"]
    assert path_cost(graph, path) == 11
    assert explored == ["S", "A", "B", "C", "D", "E", "G"]


def test_bfs_prefers_fewer_edges_over_lower_cost():
    path, _ = bfs(DIRECT_VS_CHEAP, "S", "G")

    assert path == ["S", "G"]


def test_ucs_on_the_example_graph(preloaded, path_cost):
    graph, start, goal, _ = preloaded

    path, explored = ucs(graph, start, goal)

    assert path == ["S", "B", "D", "G"]
    assert path_cost(graph, path) == 9
    assert explored == ["S", "A", "C", "B", "D", "E", "G"]


def test_ucs_prefers_lower_cost_over_fewer_edges():
    path, _ = ucs(DIRECT_VS_CHEAP, "S", "G")

    assert path == ["S", "A", "G"]


def test_dfs_on_the_example_graph(preloaded, path_cost):
    graph, start, goal, _ = preloaded

    path, explored = dfs(graph, start, goal)

    assert path == ["S", "B", "E", "G"]
    assert path_cost(graph, path) == 9
    assert explored == ["S", "B", "E", "G"]


def test_dfs_expands_the_last_neighbor_first():
    graph = {"S": [("A", 1), ("B", 1)], "A": [], "B": [], "G": []}

    _, explored = dfs(graph, "S", "G")

    assert explored == ["S", "B", "A"]


@pytest.mark.parametrize("limit", [0, 1, 2])
def test_dls_fails_when_the_limit_is_too_small(preloaded, limit):
    graph, start, goal, _ = preloaded

    path, _ = dls(graph, start, goal, limit)

    assert path is None


def test_dls_with_limit_zero_only_checks_the_start(preloaded):
    graph, start, goal, _ = preloaded

    assert dls(graph, start, goal, 0) == (None, ["S"])


def test_dls_finds_the_goal_at_the_exact_depth(preloaded):
    graph, start, goal, _ = preloaded

    path, explored = dls(graph, start, goal, 3)

    assert path == ["S", "A", "C", "G"]
    assert explored == ["S", "A", "C", "G"]


def test_dls_tells_cutoff_apart_from_failure():
    # IDS relies on this: it only goes deeper after a cutoff
    chain = {"S": [("A", 1)], "A": [("G", 1)], "G": []}
    dead_end = {"S": [], "G": []}

    assert _dls(chain, "S", "G", 1)[1] == "cutoff"
    assert _dls(dead_end, "S", "G", 1)[1] == "failure"


def test_ids_on_the_example_graph(preloaded):
    graph, start, goal, _ = preloaded

    path, explored = ids(graph, start, goal)

    assert path == ["S", "A", "C", "G"]
    # One group per depth limit: 0, 1, 2 and 3
    assert explored == [
        "S",
        "S", "A", "B",
        "S", "A", "C", "D", "B", "D", "E",
        "S", "A", "C", "G",
    ]


def test_ids_returns_the_shallowest_path():
    # A plain depth-first order would reach G through A and B first
    graph = {"S": [("A", 1), ("G", 50)], "A": [("B", 1)], "B": [("G", 1)], "G": []}

    path, _ = ids(graph, "S", "G")

    assert path == ["S", "G"]
