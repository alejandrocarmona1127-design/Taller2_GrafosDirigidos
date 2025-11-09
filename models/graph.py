from collections import deque

class Graph:
    def __init__(self):
        self.vertices = {}
        self.adj_list = {}

    # CRUD de vértices
    def add_vertex(self, vertex):
        if vertex.id in self.vertices:
            return False
        self.vertices[vertex.id] = vertex
        self.adj_list[vertex.id] = set()
        return True

    def remove_vertex(self, vertex_id):
        if vertex_id not in self.vertices:
            return False
        del self.vertices[vertex_id]
        del self.adj_list[vertex_id]
        for edges in self.adj_list.values():
            edges.discard(vertex_id)
        return True

    def update_vertex(self, vertex_id, name=None, role=None):
        if vertex_id not in self.vertices:
            return False
        if name:
            self.vertices[vertex_id].name = name
        if role:
            self.vertices[vertex_id].role = role
        return True

    # CRUD de aristas dirigidas
    def add_edge(self, from_id, to_id):
        if from_id not in self.vertices or to_id not in self.vertices:
            return False
        if from_id == to_id:
            return False
        self.adj_list[from_id].add(to_id)
        return True

    def remove_edge(self, from_id, to_id):
        if from_id in self.adj_list:
            self.adj_list[from_id].discard(to_id)
            return True
        return False

    # MÉTRICAS
    def indegree(self, v_id):
        return sum(v_id in edges for edges in self.adj_list.values())

    def outdegree(self, v_id):
        return len(self.adj_list.get(v_id, []))

    def users_with_indegree_zero(self):
        return [v for v in self.vertices if self.indegree(v) == 0]

    def most_influential(self):
        max_in = max((self.indegree(v) for v in self.vertices), default=0)
        return [v for v in self.vertices if self.indegree(v) == max_in]

    def most_active(self):
        max_out = max((self.outdegree(v) for v in self.vertices), default=0)
        return [v for v in self.vertices if self.outdegree(v) == max_out]

    # RECORRIDO BFS
    def bfs(self, start):
        if start not in self.vertices:
            return [], 0
        visited, order = set(), []
        queue = deque([start])
        while queue:
            node = queue.popleft()
            if node not in visited:
                visited.add(node)
                order.append(node)
                queue.extend(self.adj_list[node] - visited)
        return order, len(order)

    # RECORRIDO DFS COMPLETO
    def dfs_full(self):
        visited, discovery, stack = set(), [], set()
        has_cycle = False

        def dfs(u):
            nonlocal has_cycle
            visited.add(u)
            stack.add(u)
            discovery.append(u)
            for v in self.adj_list[u]:
                if v not in visited:
                    dfs(v)
                elif v in stack:
                    has_cycle = True
            stack.remove(u)

        for v in self.vertices:
            if v not in visited:
                dfs(v)
        return discovery, has_cycle

    # CONSULTAS
    def is_reachable(self, from_id, to_id):
        order, _ = self.bfs(from_id)
        return to_id in order

    def get_adjacency(self):
        return {k: list(v) for k, v in self.adj_list.items()}
