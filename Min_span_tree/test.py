import heapq

def dijkstra(self, start, end):
    if start not in self.vertices or end not in self.vertices:
        raise Exception("Start or end vertex not in graph")

    distance = {vertex: float('inf') for vertex in self.vertices}
    prior = {vertex: None for vertex in self.vertices}

    distance[start] = 0
    heap = [(0, start)]  # (khoảng cách, đỉnh)

    while heap:
        current_dist, current = heapq.heappop(heap)

        # Nếu khoảng cách đã tối ưu thì bỏ qua
        if current_dist > distance[current]:
            continue

        for adj, weight in self.vertices[current].items():
            total = current_dist + weight
            if total < distance[adj]:
                distance[adj] = total
                prior[adj] = current
                heapq.heappush(heap, (total, adj))

    # Truy vết đường đi
    if prior[end] is None:
        return None  # Không có đường đi

    path = []
    cur = end
    while cur is not None:
        path.insert(0, cur)
        cur = prior[cur]

    return path
