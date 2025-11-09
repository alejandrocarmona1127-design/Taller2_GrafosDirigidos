from models.vertex import Vertex
from models.graph import Graph
from views.console_view import ConsoleView

class GraphController:
    def __init__(self):
        self.graph = Graph()

    def run(self):
        # ----------------------------------------------------------------------
        # 1. Inicialización y carga de datos base
        # ----------------------------------------------------------------------
        ConsoleView.print_header("INICIO DEL SISTEMA - GRAFO DIRIGIDO (CampusNet)")
        self.seed_graph()

        # Mostrar la estructura del grafo inicial
        ConsoleView.print_adjacency(self.graph)

        # ----------------------------------------------------------------------
        # 2. Recorridos BFS desde 3 usuarios diferentes
        # ----------------------------------------------------------------------
        ConsoleView.print_header("RECORRIDOS EN ANCHURA (BFS)")
        for start in ["U1", "U5", "U9"]:
            order, reached = self.graph.bfs(start)
            ConsoleView.print_bfs(start, order, reached)

        # ----------------------------------------------------------------------
        # 3. Recorrido DFS completo y detección de ciclos
        # ----------------------------------------------------------------------
        discovery, has_cycle = self.graph.dfs_full()
        ConsoleView.print_dfs(discovery, has_cycle)

        # ----------------------------------------------------------------------
        # 4. Cálculo de métricas del grafo
        # ----------------------------------------------------------------------
        ConsoleView.print_metrics(self.graph)

        # ----------------------------------------------------------------------
        # 5. Consultas de alcanzabilidad entre usuarios
        # ----------------------------------------------------------------------
        ConsoleView.print_header("CONSULTAS DE ALCANZABILIDAD")
        ConsoleView.print_message(f"¿U1 alcanza a U3? {self.graph.is_reachable('U1', 'U3')}")
        ConsoleView.print_message(f"¿U3 alcanza a U1? {self.graph.is_reachable('U3', 'U1')}")
        print()

        # ----------------------------------------------------------------------
        # 6. Operaciones CRUD sobre usuarios y relaciones
        # ----------------------------------------------------------------------
        ConsoleView.print_header("OPERACIONES CRUD")

        # Crear un nuevo usuario y relación
        new_user = Vertex("U13", "Nuevo Usuario", "Egresado")
        self.graph.add_vertex(new_user)
        self.graph.add_edge("U13", "U2")
        ConsoleView.print_message("Después de AGREGAR un nuevo usuario (U13) y relación con U2:")
        ConsoleView.print_adjacency(self.graph)

        # Actualizar datos del usuario
        self.graph.update_vertex("U13", name="Usuario Editado")
        ConsoleView.print_message("Después de ACTUALIZAR el nombre del usuario U13:")
        ConsoleView.print_adjacency(self.graph)

        # Eliminar relación y usuario
        self.graph.remove_edge("U13", "U2")
        self.graph.remove_vertex("U13")
        ConsoleView.print_message("Después de ELIMINAR al usuario U13 y su relación:")
        ConsoleView.print_adjacency(self.graph)

        # ----------------------------------------------------------------------
        # 7. Cierre del programa
        # ----------------------------------------------------------------------
        ConsoleView.print_header("FIN DE LA EJECUCIÓN")
        ConsoleView.print_message("Ejecución completada correctamente. ¡Buen trabajo!")

    def seed_graph(self):
        users = [
            Vertex("U1", "Ana Pérez", "Estudiante"),
            Vertex("U2", "Carlos Gómez", "Profesor"),
            Vertex("U3", "Luis Martínez", "Estudiante"),
            Vertex("U4", "Diana Ruiz", "Egresado"),
            Vertex("U5", "Marta López", "Profesor"),
            Vertex("U6", "Andrés Díaz", "Estudiante"),
            Vertex("U7", "Sofía Castro", "Egresado"),
            Vertex("U8", "Pedro Álvarez", "Estudiante"),
            Vertex("U9", "Laura Mejía", "Profesor"),
            Vertex("U10", "Javier Suárez", "Egresado"),
            Vertex("U11", "Camila Rojas", "Estudiante"),
            Vertex("U12", "Miguel Torres", "Profesor")
        ]
        for u in users:
            self.graph.add_vertex(u)

        edges = [
            ("U1","U2"),("U1","U3"),("U1","U4"),("U1","U5"),
            ("U5","U2"),("U5","U3"),("U5","U6"),("U5","U7"),
            ("U3","U8"),("U8","U11"),("U11","U3"),
            ("U2","U9"),("U4","U10"),("U6","U2"),("U7","U6"),
            ("U9","U12"),("U10","U12"),("U12","U9"),("U8","U5")
        ]
        for a,b in edges:
            self.graph.add_edge(a,b)
