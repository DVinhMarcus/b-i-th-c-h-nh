import time
s = time.time()
# main.py
from graph import Graph  # giả sử bạn lưu lớp Graph ở file graph.py

g = Graph()
for v in ['A', 'B', 'C', 'D', 'E', 'F', 'G']:
    g.add_vertex(v)

g.add_edge('A', 'B', 1)
g.add_edge('A', 'C', 1)
g.add_edge('B', 'D', 1)
g.add_edge('C', 'D', 1)
g.add_edge('D', 'E', 1)
g.add_edge('E', 'C', 1)  # tạo vòng lặp C -> D -> E -> C
g.add_edge('B', 'F', 1)
g.add_edge('F', 'G', 1)
g.add_edge('G', 'D', 1)  # tạo đường phụ vòng về D

# result = g.DFS('A')
# print("DFS:", result)

# r2 = g.dijkstra('A', 'G')
# print("shortest path NO priority", r2)

# r3 = g.dijkstra_bfs_priority('A', 'G')
# print("shortest path WITH priority", r3)

r4 = g.min_span_tree("A")
print("spanning tree", r4)

e = time.time()
print("Time elapsed:", e - s, "seconds")