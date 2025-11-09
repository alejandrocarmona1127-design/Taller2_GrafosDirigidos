class ConsoleView:
    @staticmethod
    def print_header(title):
        print("=" * 70)
        print(title)
        print("=" * 70)

    @staticmethod
    def print_adjacency(graph):
        ConsoleView.print_header("Lista de Adyacencia")
        for k, v in graph.get_adjacency().items():
            vertex = graph.vertices[k]
            print(f"{vertex} -> {v}")
        print()

    @staticmethod
    def print_bfs(start, order, reached):
        print(f"BFS desde {start}: {order} | Alcanzados: {reached}\n")

    @staticmethod
    def print_dfs(discovery, has_cycle):
        ConsoleView.print_header("DFS Completo")
        print(f"Orden: {discovery}")
        print(f"Ciclo detectado: {'Sí' if has_cycle else 'No'}\n")

    @staticmethod
    def print_metrics(graph):
        ConsoleView.print_header("Métricas del Grafo")
        print("Usuarios con indegree 0:", graph.users_with_indegree_zero())
        print("Más influyentes:", graph.most_influential())
        print("Más activos:", graph.most_active())
        print()

    @staticmethod
    def print_message(msg):
        print(msg)
