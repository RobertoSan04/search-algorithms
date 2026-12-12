# Search Algorithms

[![tests](https://github.com/RobertoSan04/search-algorithms/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/RobertoSan04/search-algorithms/actions/workflows/tests.yml)

Seven classic graph search algorithms in Python, using only the standard library. An interactive terminal menu runs them on your own graph or on a preloaded one, so you can compare the paths they find and the order in which they explore nodes.

## Algorithms

| Algorithm | Frontier | Complete | Optimal | Time | Space |
| --- | --- | --- | --- | --- | --- |
| [Breadth-First Search](algorithms/BFS.py) | FIFO queue | Yes | Fewest edges | O(V + E) | O(V) |
| [Uniform Cost Search](algorithms/UCS.py) | Priority queue on g(n) | Yes | Lowest cost | O((V + E) log V) | O(E) |
| [Depth-First Search](algorithms/DFS.py) | Stack | Yes | No | O(V + E) | O(E) |
| [Depth-Limited Search](algorithms/DLS.py) | Recursion | Only if the limit reaches the goal | No | O(b^ℓ) | O(ℓ) |
| [Iterative Deepening Search](algorithms/IDS.py) | Repeated DLS | Yes | Fewest edges | O(b^d) | O(d) |
| [Greedy Best-First Search](algorithms/Greedy_BFS.py) | Priority queue on h(n) | Yes | No | O((V + E) log V) | O(E) |
| [A*](algorithms/A_star.py) | Priority queue on g(n) + h(n) | Yes | Lowest cost, with an admissible heuristic | O((V + E) log V) with a consistent heuristic | O(E) |

`V` is the number of nodes, `E` the number of edges, `b` the branching factor, `d` the depth of the shallowest goal and `ℓ` the depth limit. Completeness and optimality assume a finite graph with non-negative costs.

The bounds describe the search itself. They leave out the path copied into each frontier entry and the list of explored nodes that every run records.

## Example

The preloaded graph, with edge costs and heuristic values. The search goes from `S` to `G`.

```mermaid
graph LR
    S(["S, h=7"]) ---|1| A(["A, h=6"])
    S ---|4| B(["B, h=4"])
    A ---|2| C(["C, h=5"])
    A ---|5| D(["D, h=3"])
    B ---|1| D
    B ---|3| E(["E, h=2"])
    C ---|8| G(["G, h=0"])
    D ---|4| G
    E ---|2| G
```

| Algorithm | Path found | Cost | Exploration order |
| --- | --- | --- | --- |
| BFS | S → A → C → G | 11 | S A B C D E G |
| UCS | S → B → D → G | **9** | S A C B D E G |
| DFS | S → B → E → G | **9** | S B E G |
| DLS (limit 3) | S → A → C → G | 11 | S A C G |
| IDS | S → A → C → G | 11 | S, S A B, S A C D B D E, S A C G |
| Greedy Best-First | S → B → E → G | **9** | S B E G |
| A* | S → B → D → G | **9** | S A C B D E G |

The cheapest path costs 9. UCS and A* are guaranteed to find a cheapest path. DFS and Greedy also reach cost 9 on this graph, but nothing guarantees it. BFS and IDS minimize the number of edges instead of the cost, and DLS returns the first path it finds within its limit.

## Getting started

Requirements:

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/)
- macOS or Linux (the menu uses `termios` to read key presses)

```bash
git clone https://github.com/RobertoSan04/search-algorithms.git
cd search-algorithms
uv run main.py
```

## Usage

Enter `p` to load the example graph or `g` to type your own, then pick an algorithm. A shortened A* session:

```text
Select an option: p
  Preloaded graph loaded successfully.

Select an option: 7
  Use preloaded heuristic? (y/n): y

--- A* ---
Path found:     S -> B -> D -> G
Explored nodes: ['S', 'A', 'C', 'B', 'D', 'E', 'G']
```

When you type your own graph, the program asks for the node names, the initial and final states, and each transition as `origin destination cost`. Edges are directed, so add both directions for an undirected graph. Costs and heuristic values must be finite, non-negative numbers.

## Tests

```bash
uv run pytest
```

The tests cover:

- The path and exploration order of each algorithm on the example graph
- Edge cases: start equal to goal, unreachable goals, cycles and edge direction
- A* optimality on 2,000 random graphs with admissible heuristics
- Input validation
- Full runs of the menu with simulated keyboard input

GitHub Actions runs them on Python 3.11 and 3.14.

## Project structure

```text
.
├── main.py          # interactive menu
├── algorithms/      # one file per algorithm
├── utils/
│   ├── graph.py     # example graph and graph input
│   └── display.py   # terminal output
└── tests/
```

## Design notes

**A\* reopens nodes.** Closing a node the first time it is expanded is only safe when the heuristic is consistent, meaning `h(n) <= cost(n, m) + h(m)` for every edge. The program accepts heuristics typed by the user, so A* keeps the cheapest known cost to each node and expands it again if a cheaper way appears. This stays optimal for any admissible heuristic. The price is that an inconsistent heuristic can cause repeated expansions, exponential in the worst case.

**DFS and DLS explore in different orders.** DFS uses a stack, so it follows the last neighbor first. DLS and IDS are recursive and follow neighbors in the order the edges were added.

## About

Individual project for the Artificial Intelligence course (6th semester) at Universidad Autónoma de Nuevo León (UANL).
