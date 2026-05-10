import heapq
from collections import defaultdict


def multi_source_dijkstra(n, graph, sources):
    dist = [float('inf')] * n
    heap = []

    for s in sources:
        dist[s] = 0
        heapq.heappush(heap, (0, s))

    while heap:
        d, v = heapq.heappop(heap)

        if d > dist[v]:
            continue

        for to, w in graph[v]:
            nd = d + w
            if nd < dist[to]:
                dist[to] = nd
                heapq.heappush(heap, (nd, to))

    return dist


def evacuation_time(n, edges, shelters):
    graph = defaultdict(list)

    for a, b, w in edges:
        graph[a].append((b, w))
        graph[b].append((a, w))

    dist = multi_source_dijkstra(n, graph, shelters)

    max_time = max(dist)

    return dist, max_time