import pytest

from utils.graph import preloaded_graph


@pytest.fixture
def preloaded():
    """The example graph as (graph, start, goal, heuristic)."""
    return preloaded_graph()


@pytest.fixture
def path_cost():
    """A function that adds up the edge costs along a path."""
    def cost(graph, path):
        return sum(dict(graph[a])[b] for a, b in zip(path, path[1:]))

    return cost
