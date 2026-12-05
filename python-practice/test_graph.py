import unittest

from graph import Graph


class TestGraph(unittest.TestCase):
    def test_depth_first_traversals(self):
        graph = Graph(6, directed=False)
        graph.add_edge(0, 1)
        graph.add_edge(0, 2)
        graph.add_edge(1, 3)
        graph.add_edge(2, 4)

        expected_vertices = {0, 1, 2, 3, 4}
        for traversal in (graph.dfs_recursive(0), graph.dfs_iterative(0)):
            self.assertEqual(traversal[0], 0)
            self.assertEqual(set(traversal), expected_vertices)
            self.assertEqual(len(traversal), len(expected_vertices))

    def test_breadth_first_traversal(self):
        graph = Graph(6, directed=False)
        graph.add_edge(0, 1)
        graph.add_edge(0, 2)
        graph.add_edge(1, 3)
        graph.add_edge(2, 4)

        traversal = graph.bfs_iterative(0)
        self.assertEqual(traversal[0], 0)
        self.assertEqual(set(traversal), {0, 1, 2, 3, 4})
        self.assertEqual(len(traversal), 5)
        self.assertLess(traversal.index(1), traversal.index(3))
        self.assertLess(traversal.index(2), traversal.index(4))

    def test_topological_sorts(self):
        graph = Graph(5, directed=True)
        edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]
        for source, destination in edges:
            graph.add_edge(source, destination)

        for sort in (graph.topo_sort_dfs(), graph.topo_sort_bfs_kahns()):
            self.assertEqual(set(sort), set(range(5)))
            self.assertEqual(len(sort), 5)
            positions = {vertex: index for index, vertex in enumerate(sort)}
            for source, destination in edges:
                self.assertLess(positions[source], positions[destination])

    def test_undirected_cycle_detection(self):
        cyclic_graph = Graph(3, directed=False)
        cyclic_graph.add_edge(0, 1)
        cyclic_graph.add_edge(1, 2)
        cyclic_graph.add_edge(2, 0)

        acyclic_graph = Graph(4, directed=False)
        acyclic_graph.add_edge(0, 1)
        acyclic_graph.add_edge(1, 2)

        for method_name in (
            "is_cyclic_undirected_dfs_recursive",
            "is_cyclic_undirected_dfs_iterative",
            "is_cyclic_undirected_bfs_iterative",
        ):
            with self.subTest(method=method_name):
                self.assertTrue(getattr(cyclic_graph, method_name)())
                self.assertFalse(getattr(acyclic_graph, method_name)())

    def test_directed_cycle_detection(self):
        cyclic_graph = Graph(3, directed=True)
        cyclic_graph.add_edge(0, 1)
        cyclic_graph.add_edge(1, 2)
        cyclic_graph.add_edge(2, 0)

        acyclic_graph = Graph(3, directed=True)
        acyclic_graph.add_edge(0, 1)
        acyclic_graph.add_edge(1, 2)

        self.assertTrue(cyclic_graph.is_cyclic_directed_path_stack())
        self.assertFalse(acyclic_graph.is_cyclic_directed_path_stack())

    def test_num_connected_components(self):
        graph = Graph(5, directed=False)
        graph.add_edge(0, 1)
        graph.add_edge(1, 2)
        graph.add_edge(3, 4)

        self.assertEqual(graph.num_connected_components(), 2)


if __name__ == "__main__":
    unittest.main()