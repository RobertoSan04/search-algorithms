"""End-to-end runs of the interactive menu with simulated keyboard input."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_menu(*lines):
    """Run main.py, typing the given lines. An empty line is "press any key"."""
    return subprocess.run(
        [sys.executable, "main.py"],
        input="".join(f"{line}\n" for line in lines),
        capture_output=True,
        text=True,
        cwd=ROOT,
        timeout=10,
    )


def found_paths(output):
    return [
        line.removeprefix("Path found:").strip()
        for line in output.splitlines()
        if line.startswith("Path found:")
    ]


def test_runs_all_seven_algorithms_on_the_preloaded_graph():
    result = run_menu(
        "p", "",
        "1", "",
        "2", "",
        "3", "",
        "4", "3", "",  # DLS asks for a depth limit
        "5", "",
        "6", "y", "",  # informed searches ask to reuse the heuristic
        "7", "y", "",
        "0",
    )

    assert result.returncode == 0, result.stderr
    assert found_paths(result.stdout) == [
        "S -> A -> C -> G",  # BFS
        "S -> B -> D -> G",  # UCS
        "S -> B -> E -> G",  # DFS
        "S -> A -> C -> G",  # DLS
        "S -> A -> C -> G",  # IDS
        "S -> B -> E -> G",  # Greedy
        "S -> B -> D -> G",  # A*
    ]


def test_builds_a_new_graph_and_searches_it():
    result = run_menu("g", "2", "S G", "S", "G", "1", "S G 5", "", "2", "", "0")

    assert result.returncode == 0, result.stderr
    assert found_paths(result.stdout) == ["S -> G"]


def test_asks_for_a_graph_before_searching():
    result = run_menu("1", "", "0")

    assert result.returncode == 0, result.stderr
    assert "No graph loaded" in result.stdout
