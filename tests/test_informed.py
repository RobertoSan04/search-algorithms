"""Greedy Best-First Search and A*."""
import math
import random

from algorithms.A_star import a_star
from algorithms.Greedy_BFS import greedy_bfs
from algorithms.UCS import ucs


def test_greedy_on_the_example_graph(preloaded, path_cost):
    graph, start, goal, heuristic = preloaded

    path, explored = greedy_bfs(graph, start, goal, heuristic)

    assert path == ["S", "B", "E", "G"]
    assert path_cost(graph, path) == 9
    assert explored == ["S", "B", "E", "G"]


def test_greedy_follows_the_heuristic_even_if_it_costs_more():
    graph = {"S": [("A", 1), ("B", 1)], "A": [("G", 100)], "B": [("G", 1)], "G": []}
    heuristic = {"S": 3, "A": 1, "B": 2, "G": 0}

    path, _ = greedy_bfs(graph, "S", "G", heuristic)

    assert path == ["S", "A", "G"]


def test_a_star_on_the_example_graph(preloaded, path_cost):
    graph, start, goal, heuristic = preloaded

    path, explored = a_star(graph, start, goal, heuristic)

    assert path == ["S", "B", "D", "G"]
    assert path_cost(graph, path) == 9
    assert explored == ["S", "A", "C", "B", "D", "E", "G"]


def test_a_star_with_a_zero_heuristic_costs_the_same_as_ucs(preloaded, path_cost):
    graph, start, goal, _ = preloaded
    zero = {node: 0 for node in graph}

    a_star_path, _ = a_star(graph, start, goal, zero)
    ucs_path, _ = ucs(graph, start, goal)

    assert path_cost(graph, a_star_path) == path_cost(graph, ucs_path)


def test_a_star_is_optimal_with_an_inconsistent_heuristic(path_cost):
    # Admissible but not consistent: h(A) = 4 drops to h(C) = 0 over an edge of cost 1
    graph = {"S": [("A", 1), ("B", 1)], "A": [("C", 1)], "B": [("C", 2)], "C": [("G", 3)], "G": []}
    heuristic = {"S": 0, "A": 4, "B": 0, "C": 0, "G": 0}

    path, explored = a_star(graph, "S", "G", heuristic)

    assert path == ["S", "A", "C", "G"]
    assert path_cost(graph, path) == 5
    assert explored.count("C") == 2  # reopened after finding a cheaper way in


def true_costs_to(graph, goal):
    """The real cheapest cost from every node to the goal (Bellman-Ford)."""
    cost = {node: math.inf for node in graph}
    cost[goal] = 0
    for _ in graph:
        for node, edges in graph.items():
            for neighbor, edge_cost in edges:
                cost[node] = min(cost[node], edge_cost + cost[neighbor])
    return cost


def test_a_star_is_optimal_on_random_graphs_with_admissible_heuristics(path_cost):
    rng = random.Random(0)  # fixed seed, so every run checks the same graphs

    for case in range(2000):
        nodes = [f"n{i}" for i in range(rng.randint(2, 7))]
        graph = {
            u: [(v, rng.randint(0, 9)) for v in nodes if v != u and rng.random() < 0.4]
            for u in nodes
        }
        start, goal = nodes[0], nodes[-1]
        best = true_costs_to(graph, goal)
        # Any value from 0 up to the true cost is admissible, consistent or not
        heuristic = {node: rng.uniform(0, min(cost, 20)) for node, cost in best.items()}

        path, _ = a_star(graph, start, goal, heuristic)

        if best[start] == math.inf:
            assert path is None, f"case {case}"
        else:
            assert path is not None, f"case {case}"
            assert path_cost(graph, path) == best[start], f"case {case}"
