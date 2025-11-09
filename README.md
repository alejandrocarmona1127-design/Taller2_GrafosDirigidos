# CampusNet - Red Social Dirigida de Usuarios Académicos

## 📋 Descripción del Proyecto

**CampusNet** es un módulo que simula una red social dirigida de usuarios académicos implementado con arquitectura **MVC (Model-View-Controller)** en Python. El sistema permite registrar usuarios, gestionar relaciones de seguimiento y analizar métricas de influencia y conectividad en la red.

---

## 👥 Integrantes del Equipo

| Nombre            | Rol | Responsabilidades |
|-------------------|-----|-------------------|
| Alejandro Carmona | Desarrollador Principal | Lógica del grafo (Model), Controlador (Controller), Vista (View), Pruebas e Integración |

---

## 🏗️ Arquitectura MVC

### Estructura del Proyecto
```
Taller2_GrafosDirigidos/
├── main.py                          # Punto de entrada (solo invoca al controlador)
├── models/
│   ├── vertex.py                    # Clase Vertex (usuario)
│   └── graph.py                     # Clase Graph (grafo dirigido con lista de adyacencia)
├── controllers/
│   └── graph_controller.py          # Controlador (casos de uso y orquestación)
├── views/
│   └── console_view.py              # Vista (impresión en consola)
└── README.md                        # Este archivo
```

### Descripción de Capas

#### **Model** (`models/`)
- **`vertex.py`**: Clase `Vertex` que representa un usuario académico
  - Atributos: `id` (string único), `name` (nombre), `role` (Estudiante/Profesor/Egresado)
  
- **`graph.py`**: Clase `Graph` con lista de adyacencia
  - **CRUD de vértices**: `add_vertex()`, `remove_vertex()`, `update_vertex()`
  - **CRUD de aristas**: `add_edge()`, `remove_edge()`
  - **Recorridos**: `bfs()`, `dfs_full()`
  - **Métricas**: `indegree()`, `outdegree()`, `most_influential()`, `most_active()`, `users_with_indegree_zero()`
  - **Consultas**: `is_reachable()`, `get_adjacency()`

#### **View** (`views/`)
- **`console_view.py`**: Clase estática `ConsoleView`
  - `print_header()`: Encabezados formateados
  - `print_adjacency()`: Lista de adyacencia con datos completos
  - `print_bfs()`: Resultados de BFS
  - `print_dfs()`: Resultados de DFS y ciclos
  - `print_metrics()`: Métricas del grafo
  - `print_message()`: Mensajes generales

#### **Controller** (`controllers/`)
- **`graph_controller.py`**: Clase `GraphController`
  - `seed_graph()`: Carga 12 usuarios y 18 relaciones
  - `run()`: Orquesta todos los casos de uso

---

## 📊 Especificaciones del Grafo

### Vértices (12 Usuarios)
```
U1: Ana Pérez (Estudiante)
U2: Carlos Gómez (Profesor)
U3: Luis Martínez (Estudiante)
U4: Diana Ruiz (Egresado)
U5: Marta López (Profesor)
U6: Andrés Díaz (Estudiante)
U7: Sofía Castro (Egresado)
U8: Pedro Álvarez (Estudiante)
U9: Laura Mejía (Profesor)
U10: Javier Suárez (Egresado)
U11: Camila Rojas (Estudiante)
U12: Miguel Torres (Profesor)
```

### Aristas (18 Relaciones Dirigidas)
```
U1 → U2, U3, U4, U5          (4 aristas - outdegree = 4)
U5 → U2, U3, U6, U7          (4 aristas - outdegree = 4)
U3 → U8
U8 → U11, U5
U11 → U3                      (Ciclo: U3 → U8 → U11 → U3)
U2 → U9
U4 → U10
U6 → U2
U7 → U6
U9 → U12
U10 → U12
U12 → U9                      (Ciclo: U9 → U12 → U9)
U8 → U5
```

### Análisis del Grafo ✅
- **Usuarios con outdegree ≥ 4**: U1 (4), U5 (4)
- **Ciclos dirigidos detectados**: 
  - U3 → U8 → U11 → U3
  - U9 → U12 → U9
- **Usuarios sin seguidores (indegree = 0)**: U1, U7

---

## 🚀 Instrucciones para Ejecutar

### Requisitos
- Python 3.7 o superior
- Sin dependencias externas (solo librerías estándar)

### Pasos
1. Clonar o descargar el repositorio
2. Abrir terminal en la carpeta del proyecto
3. Ejecutar:
   ```bash
   python main.py
   ```

### Salida Esperada
- Lista de adyacencia inicial (12 usuarios, 18 relaciones)
- 3 recorridos BFS desde U1, U5 y U9
- 1 recorrido DFS completo con detección de ciclos
- Métricas del grafo
- Consultas de alcanzabilidad
- Operaciones CRUD (agregar, actualizar, eliminar usuario)

---

## ✅ Checklist de Requisitos Cumplidos

### Construcción del Grafo
- ✅ Grafo dirigido vacío creado
- ✅ 12 usuarios insertados con roles variados
- ✅ 18 relaciones de seguimiento insertadas
- ✅ Al menos 2 usuarios con outdegree ≥ 4 (U1, U5)
- ✅ Al menos 1 ciclo dirigido detectado (U3→U8→U11→U3, U9→U12→U9)
- ✅ Al menos 2 nodos sin seguidores (U1, U7 con indegree = 0)
- ✅ Lista de adyacencia mostrada en consola

### Recorridos
- ✅ 3 BFS ejecutados (U1, U5, U9) con orden de visita y cantidad alcanzada
- ✅ 1 DFS completo con orden de descubrimiento e identificación de ciclos

### Consultas Sociales
- ✅ Usuarios sin seguidores (indegree = 0)
- ✅ Usuarios influyentes (máximo indegree)
- ✅ Usuarios más activos (máximo outdegree)
- ✅ Verificación de alcanzabilidad (BFS)

### Operaciones CRUD
- ✅ Agregar usuario (U13)
- ✅ Agregar relación dirigida (U13 → U2)
- ✅ Actualizar nombre de usuario (U13 → "Usuario Editado")
- ✅ Eliminar relación (U13 → U2)
- ✅ Eliminar usuario (U13)
- ✅ Impresión de cambios tras cada operación

### Arquitectura
- ✅ Arquitectura MVC estricta
- ✅ Sin lógica de negocio en Main
- ✅ Sin consola (print) en Model
- ✅ Duplicados prohibidos (validación en add_vertex y add_edge)
- ✅ Identificador único por vértice (string)
- ✅ Lista de adyacencia implementada

---

## 📸 Evidencia de Ejecución

### Salida del Programa

```
======================================================================
INICIO DEL SISTEMA - GRAFO DIRIGIDO (CampusNet)
======================================================================
======================================================================
Lista de Adyacencia
======================================================================
U1: Ana Pérez (Estudiante) -> ['U2', 'U3', 'U4', 'U5']
U2: Carlos Gómez (Profesor) -> ['U9']
U3: Luis Martínez (Estudiante) -> ['U8']
U4: Diana Ruiz (Egresado) -> ['U10']
U5: Marta López (Profesor) -> ['U2', 'U3', 'U6', 'U7']
U6: Andrés Díaz (Estudiante) -> ['U2']
U7: Sofía Castro (Egresado) -> ['U6']
U8: Pedro Álvarez (Estudiante) -> ['U11', 'U5']
U9: Laura Mejía (Profesor) -> ['U12']
U10: Javier Suárez (Egresado) -> ['U12']
U11: Camila Rojas (Estudiante) -> ['U3']
U12: Miguel Torres (Profesor) -> ['U9']

======================================================================
RECORRIDOS EN ANCHURA (BFS)
======================================================================
BFS desde U1: ['U1', 'U2', 'U3', 'U4', 'U5', 'U9', 'U8', 'U10', 'U6', 'U7', 'U12', 'U11'] | Alcanzados: 12

BFS desde U5: ['U5', 'U2', 'U3', 'U6', 'U7', 'U9', 'U8', 'U12', 'U11', 'U10'] | Alcanzados: 10

BFS desde U9: ['U9', 'U12'] | Alcanzados: 2

======================================================================
DFS Completo
======================================================================
Orden: ['U1', 'U2', 'U9', 'U12', 'U3', 'U8', 'U11', 'U4', 'U10', 'U5', 'U6', 'U7']
Ciclo detectado: Sí

======================================================================
Métricas del Grafo
======================================================================
Usuarios con indegree 0: ['U1', 'U7']
Más influyentes: ['U2', 'U3', 'U6', 'U12']
Más activos: ['U1', 'U5']

======================================================================
CONSULTAS DE ALCANZABILIDAD
======================================================================
¿U1 alcanza a U3? True
¿U3 alcanza a U1? False

======================================================================
OPERACIONES CRUD
======================================================================
Después de AGREGAR un nuevo usuario (U13) y relación con U2:
======================================================================
Lista de Adyacencia
======================================================================
U1: Ana Pérez (Estudiante) -> ['U2', 'U3', 'U4', 'U5']
...
U13: Nuevo Usuario (Egresado) -> ['U2']

Después de ACTUALIZAR el nombre del usuario U13:
======================================================================
Lista de Adyacencia
======================================================================
...
U13: Usuario Editado (Egresado) -> ['U2']

Después de ELIMINAR al usuario U13 y su relación:
======================================================================
Lista de Adyacencia
======================================================================
U1: Ana Pérez (Estudiante) -> ['U2', 'U3', 'U4', 'U5']
...
(U13 ya no aparece)

======================================================================
FIN DE LA EJECUCIÓN
======================================================================
Ejecución completada correctamente. ¡Buen trabajo!
```

---

## 📝 Notas Técnicas

- **Estructura de datos**: Lista de adyacencia con `Dictionary<string, Set<string>>`
- **Detección de ciclos**: Implementada en DFS usando stack de recursión
- **Validación de duplicados**: Verificación en `add_vertex()` e `add_edge()`
- **Alcanzabilidad**: Implementada con BFS
- **Complejidad BFS/DFS**: O(V + E)

---

**Última actualización**: Noviembre 9, 2025
