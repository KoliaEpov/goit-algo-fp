import heapq
import math
import networkx as nx
import matplotlib.pyplot as plt


def dijkstra_with_heap(graph, start_vertex):
    distances = {vertex: math.inf for vertex in graph}
    distances[start_vertex] = 0

    previous = {vertex: None for vertex in graph}

    heap = [(0, start_vertex)]

    while heap:
        current_distance, current_vertex = heapq.heappop(heap)

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, attrs in graph[current_vertex].items():
            weight = attrs["weight"]
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_vertex
                heapq.heappush(heap, (new_distance, neighbor))

    return distances, previous


def restore_path(previous, start, target):
    path = []
    current = target
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    if path and path[0] == start:
        return path
    return []


def main():
    graph = {
        "A": {"B": {"weight": 5}, "C": {"weight": 2}},
        "B": {"A": {"weight": 5}, "C": {"weight": 1}, "D": {"weight": 3}},
        "C": {"A": {"weight": 2}, "B": {"weight": 1}, "D": {"weight": 7}},
        "D": {"B": {"weight": 3}, "C": {"weight": 7}},
    }

    G = nx.Graph()
    for u, neighbors in graph.items():
        for v, attrs in neighbors.items():
            G.add_edge(u, v, **attrs)

    pos = nx.spring_layout(G)
    plt.figure(figsize=(6, 4))
    nx.draw(G, pos, with_labels=True, node_size=700, font_size=10, width=1.5)
    edge_labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.title("Пraph")
    plt.show()

    start = "A"
    distances, previous = dijkstra_with_heap(graph, start)

    print(f"Result table for {start}:")
    for v, d in distances.items():
        print(f"{start} → {v}: {d}")

    print("\n")
    end = "D"
    path = restore_path(previous, start, end)
    print(f"Shortest path {start} → {end}: {path}, weight = {distances[end]}")


if __name__ == "__main__":
    main()
