import stack_list
from queue import PriorityQueue

#sử dụng thêm cách thể hiện các đỉnh kề bằng matrix
class Graph:
    def __init__(self):
        self.vertices = dict()

    def add_vertex(self, vertex):
        if vertex in self.vertices:
            return Exception('exist vertex')
        else:
            self.vertices[vertex] = dict()


    # sai vi phai ktra canh
    def add_edge(self, v1, v2, weight):
        if v1 not in self.vertices or v2 not in self.vertices:
            raise Exception('vertices not found')

        else:
            self.vertices[v1][v2] = weight

    def add_edge_bi(self, v1, v2, weight):
        if v1 not in self.vertices or v2 not in self.vertices:
            raise Exception('vertices not found')


        else:
            self.vertices[v1][v2] = weight
            self.vertices[v2][v1] = weight

    # loop for each adjacent of a node in original insertion
    def BFS(self, start):
        if start in self.vertices:
            # queue
            q = []
            #thấy hành động lần lượt xử lý
            # printing
            visited = set()

            q.append(start)
#not empty
            while q:
                current = q.pop(0)
                for i in self.vertices[current]:
                    if i not in q and i not in visited:
                        q.append(i)
                visited.add(current)
    #any adjacent
    def DFS(self, start):
        stack = stack_list.ArrayStack(15)
        visited = []

        stack.push(start)
        while not stack.is_empty():
            current = stack.pop()
            visited.append(current)

            for adj in self.vertices[current]:
                if adj not in stack.stack and adj not in visited:
                    stack.push(adj)

        return visited

    def dijkstra(self, start, end):
        if start not in self.vertices or end not in self.vertices:
            raise Exception('start or end vertex is not in graph')

        q = list()
        visited = set()

        distance = {vertex: float('inf') for vertex in self.vertices}
        prior = {vertex:None for vertex in self.vertices}

        distance[start] = 0
        q.append(start)

        while q:
             current = q.pop(0)
             visited.add(current)

             for adj in self.vertices[current]:
                 total = self.vertices[current][adj] + distance[current]
                 if adj not in q and adj not in visited:
                     q.append(adj)
                     distance[adj] = total
                     prior[adj] = current

                 else:
                     if total < distance[adj]:
                         distance[adj] = total
                         prior[adj] = current

        if prior[end] is None:
            return None  # No path

        path = []
        current = end
        while current is not None:
            path.insert(0, current)
            current = prior[current]

        return path

    def dijkstra_bfs_priority(self, start, end):
        if start not in self.vertices or end not in self.vertices:
            raise Exception('start or end vertex is not in graph')

        q = PriorityQueue()
        visited = set()

        distance = {vertex: float('inf') for vertex in self.vertices}
        prior = {vertex: None for vertex in self.vertices}

        distance[start] = 0
        q.put(start)

        while q:
            current = q.get()
            visited.add(current)


            for adj in self.vertices[current]:
                total = self.vertices[current][adj] + distance[current]
                if adj not in q.queue and adj not in visited:
                    q.put(adj)
                    distance[adj] = total
                    prior[adj] = current

                else:
                    if total < distance[adj]:
                        distance[adj] = total
                        prior[adj] = current

        if prior[end] is None:
            return None  # No path

        path = []
        current = end
        while current is not None:
            print(current)
            path.insert(0, current)
            current = prior[current]

        return path

    #bfs, prim algor
    def min_span_tree(self, start):
        visited = set()
        pq = PriorityQueue()
        mst = Graph()

        for adj,w in self.vertices[start].items():
            pq.put((w, start, adj))
            print(pq.queue)
            #w truoc để sap xep theo weight, roi den start

        visited.add(start)

        while  pq.empty():
            w,front,to = pq.get()

            if to not in visited:
                mst.add_vertex(front)
                mst.add_vertex(to)
                mst.add_edge_bi(front,to, w)

            for w, adj in self.vertices[front].items():
                pq.put((w,front, adj))

            visited.add(to)
        return mst

