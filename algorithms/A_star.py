import heapq

# Search Algorithm: A*
def a_star(graph, start, goal, heuristic):
    priority_queue = []
    heapq.heappush(priority_queue, (heuristic[start], 0, start, [start]))

    # Cheapest known cost to each node. A node is reopened when a cheaper way to it
    # appears, so the result is optimal with any admissible heuristic.
    best_g = {start: 0}
    explored = []

    while priority_queue:
        f, g, node, path = heapq.heappop(priority_queue)

        if g > best_g[node]:  # stale entry: a cheaper path was pushed later
            continue

        explored.append(node)

        if node == goal:
            return path, explored

        for neighbor, edge_cost in graph[node]:
            g_new = g + edge_cost
            if g_new < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = g_new
                f_new = g_new + heuristic[neighbor]
                heapq.heappush(priority_queue, (f_new, g_new, neighbor, path + [neighbor]))

    return None, explored
