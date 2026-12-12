"""Validation of what the user types, and how the graph is printed."""
import pytest

from main import _ask_heuristic
from utils.display import print_graph
from utils.graph import read_graph


def feed(monkeypatch, *answers):
    """Answer the input() prompts in order. Asking for more fails the test."""
    remaining = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(remaining))


def test_read_graph_builds_a_directed_graph(monkeypatch):
    feed(monkeypatch, "3", "S A G", "S", "G", "2", "S A 1", "A G 2.5")

    graph, start, goal = read_graph()

    assert graph == {"S": [("A", 1.0)], "A": [("G", 2.5)], "G": []}
    assert (start, goal) == ("S", "G")


@pytest.mark.parametrize(
    "bad_line, message",
    [
        ("S G", "exactly 3 values"),
        ("X G 1", "'X' is not a known node"),
        ("S X 1", "'X' is not a known node"),
        ("S S 1", "self-loops are not allowed"),
        ("S G -1", "cost must be non-negative"),
        ("S G abc", "cost must be a number"),
        ("S G inf", "cost must be a finite number"),
        ("S G nan", "cost must be a finite number"),
    ],
)
def test_read_graph_asks_again_after_a_bad_edge(monkeypatch, capsys, bad_line, message):
    feed(monkeypatch, "2", "S G", "S", "G", "1", bad_line, "S G 4")

    graph, _, _ = read_graph()

    assert graph == {"S": [("G", 4.0)], "G": []}
    assert message in capsys.readouterr().out


def test_read_graph_rejects_a_repeated_edge(monkeypatch, capsys):
    feed(monkeypatch, "2", "S G", "S", "G", "2", "S G 1", "S G 2", "G S 3")

    graph, _, _ = read_graph()

    assert graph == {"S": [("G", 1.0)], "G": [("S", 3.0)]}
    assert "already exists" in capsys.readouterr().out


def test_read_graph_validates_nodes_start_and_goal(monkeypatch, capsys):
    feed(monkeypatch, "two", "0", "2", "S", "S S", "S G", "X", "S", "X", "G", "0")

    graph, start, goal = read_graph()

    assert graph == {"S": [], "G": []}
    assert (start, goal) == ("S", "G")
    output = capsys.readouterr().out
    assert "enter a valid integer" in output
    assert "enter a positive integer" in output
    assert "expected 2 node names" in output
    assert "node names must be unique" in output
    assert "'X' is not in the node list" in output


def test_print_graph_hides_the_decimals_of_whole_costs(capsys):
    print_graph({"S": [("A", 1.0), ("G", 2.5)], "A": [], "G": []}, "S", "G")

    output = capsys.readouterr().out
    assert "S -> A(1), G(2.5)" in output
    assert "A -> (no edges)" in output


@pytest.mark.parametrize("bad_value", ["inf", "nan", "-1", "abc"])
def test_heuristic_asks_again_after_a_bad_value(monkeypatch, bad_value):
    feed(monkeypatch, bad_value, "2", "0")

    assert _ask_heuristic({"S": [], "G": []}) == {"S": 2.0, "G": 0.0}


def test_heuristic_can_reuse_the_preloaded_values(monkeypatch):
    feed(monkeypatch, "y")
    preloaded = {"S": 1.0, "G": 0.0}

    assert _ask_heuristic({"S": [], "G": []}, preloaded) is preloaded
