from collections import deque

class Graph:

    def __init__(self, num_vertices: int, directed: bool) -> None:
        self.num_vertices = num_vertices
        self.edges = [[] for i in range(num_vertices)]
        self.directed = directed

    def add_edge(self, source: int, dest: int) -> None:
        self.edges[source].append(dest)
        if not self.directed:
            self.edges[dest].append(source)

    def dfs_all_vertices(self) -> list[int]:
        visited = [False for i in range(self.num_vertices)]
        result = []
        for v in range(self.num_vertices):
            if not visited[v]:
                Graph.dfs_recursive_helper(v, visited, self.edges, result)
                # or Graph.dfs_iterative_helper(v, visited, self.edges, result)
        return result

    def dfs_recursive(self, source: int) -> list[int]:
        visited = [False for i in range(self.num_vertices)]
        result = []
        Graph.dfs_recursive_helper(source, visited, self.edges, result)
        return result

    @staticmethod
    def dfs_recursive_helper(
        source: int, visited: list[bool], edges: list[list[int]], result: list[int]):
        visited[source] = True
        result.append(source)
        for neighbour in edges[source]:
            if not visited[neighbour]:
                Graph.dfs_recursive_helper(neighbour, visited, edges, result)

    def dfs_iterative(self, source: int) -> list[int]:
        visited = [False for i in range(self.num_vertices)]
        result = []
        stack = [source]

        while(len(stack) > 0):
            source = stack.pop()
            visited[source] = True
            result.append(source)
            for neighbour in self.edges[source]:
                if not visited[neighbour]:
                    stack.append(neighbour)

        return result

    def bfs_iterative(self, source: int) -> list[int]:
        visited = [False for i in range(self.num_vertices)]
        result = []
        queue = deque()
        queue.append(source)

        while(len(queue) > 0):
            source = queue.popleft()
            visited[source] = True
            result.append(source)
            for neighbour in self.edges[source]:
                if not visited[neighbour]:
                    queue.append(neighbour)

        return result

    def topo_sort_dfs(self) -> list[int]:
        return []

    def topo_sort_bfs_kahns(self) -> list[int]:
        return []

    def is_cyclic_undirected_dfs_recursive(self) -> bool:
        return False

    def is_cyclic_undirected_dfs_iterative(self) -> bool:
        return False
    
    def is_cyclic_undirected_bfs_iterative(self) -> bool:
        return False
    
    def is_cyclic_directed_path_stack(self) -> bool:
        return False

    def is_cyclic_directed_path_stack(self) -> bool:
        return False

    def num_connected_components(self) -> int:
        return 0