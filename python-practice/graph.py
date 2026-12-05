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
        source: int, visited: list[bool], edges: list[list[int]], result: list[int]
    ) -> None:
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
        stack = []
        visited = [False for i in range(self.num_vertices)]
        for i in range(self.num_vertices):
            if not visited[i]:
                self.topo_sort_dfs_helper(i, visited,stack)
        return stack[::-1]

    def topo_sort_dfs_helper(
        self, source: int, visited: list[bool], stack: list[int]
    ) -> None:
        visited[source] = True
        for neighbour in self.edges[source]:
            if not visited[neighbour]:
                self.topo_sort_dfs_helper(neighbour, visited, stack)
        stack.append(source)

    def topo_sort_bfs_kahns(self) -> list[int]:
        result = []
        indegrees = [0 for i in range(self.num_vertices)]

        for edges in self.edges:
            for dest in edges:
                indegrees[dest] += 1

        queue = deque()
        for v, degree in enumerate(indegrees):
            if degree == 0:
                queue.append(v)

        while(len(queue) > 0):
            v =  queue.popleft()
            result.append(v)
            for neighbour in self.edges[v]:
                    indegrees[neighbour] -= 1
                    if indegrees[neighbour] == 0:
                        queue.append(neighbour)

        return result

    def is_cyclic_undirected_dfs_recursive(self) -> bool:
        visited = [False for i in range(self.num_vertices)]
        for v in range(self.num_vertices):
            if not visited[v]:
                if self.is_cyclic_undirected_dfs_recursive_helper(v, visited, -1):
                    return True
        return False


    def is_cyclic_undirected_dfs_recursive_helper(
        self, vertex: int, visited: list[bool], parent: int
    ) -> bool:
        visited[vertex] = True
        for neighbour in self.edges[vertex]:
            if visited[neighbour] and not parent == neighbour:
                return True
            elif not visited[neighbour]:
                if self.is_cyclic_undirected_dfs_recursive_helper(neighbour, visited, vertex):
                    return True
        return False

    def is_cyclic_undirected_dfs_iterative(self) -> bool:
        visited = [False for i in range(self.num_vertices)]
        for v in range(self.num_vertices):
            if not visited[v]:
                if self.is_cyclic_undirected_dfs_iterative_helper(v, visited):
                    return True
        return False

    def is_cyclic_undirected_dfs_iterative_helper(
        self, vertex: int, visited: list[bool]
    ) -> bool:
        visited[vertex] = True
        stack = [(vertex, -1)]

        while(len(stack) > 0):
            v, parent = stack.pop()
            visited[v] = True
            for neighbour in self.edges[v]:
                if visited[neighbour] and not neighbour == parent:
                    return True
                if not visited[neighbour]:
                    stack.append((neighbour, v))

        return False


    def is_cyclic_undirected_bfs_iterative(self) -> bool:
        visited = [False for i in range(self.num_vertices)]
        for v in range(self.num_vertices):
            if not visited[v]:
                if self.is_cyclic_undirected_bfs_iterative_helper(v, visited):
                    return True
        return False

    def is_cyclic_undirected_bfs_iterative_helper(
        self, vertex: int, visited: list[bool]
    ) -> bool:
        visited[vertex] = True
        queue = deque()
        queue.append((vertex, -1))

        while(len(queue) > 0):
            v, parent = queue.popleft()
            visited[v] = True
            for neighbour in self.edges[v]:
                if visited[neighbour] and not neighbour == parent:
                    return True
                if not visited[neighbour]:
                    queue.append((neighbour, v))

        return False

    def is_cyclic_directed_path_stack(self) -> bool:
        visited = [False for i in range(self.num_vertices)]
        for v in range(self.num_vertices):
            if not visited[v]:
                if self.is_cyclic_directed_path_stack_helper(v, visited, [v]):
                    return True
        return False

    def is_cyclic_directed_path_stack_helper(
        self, vertex: int, visited: list[bool], path: list[int]
    ) -> bool:
        path.append(vertex)
        visited[vertex] = True
        for neighbour in self.edges[vertex]:
            if visited[neighbour] and neighbour in path:
                return True
            elif not visited[neighbour]:
                path.append(neighbour)
                if self.is_cyclic_directed_path_stack_helper(neighbour, visited, path):
                    return True
        path.pop()
        return False

    def num_connected_components(self) -> int:
        visited = [False for i in range(self.num_vertices)]
        result = 0
        for v in range(self.num_vertices):
            if not visited[v]:
                Graph.dfs_recursive_helper(v, visited, self.edges, [])
                result += 1
                # or Graph.dfs_iterative_helper(v, visited, self.edges, result)
        return result