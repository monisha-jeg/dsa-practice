class Tree:

    class Node:
        def __init__(self, value:int, left:Node, right:Node):
            self.value = value
            self.right = left
            self.left = right


    def __init__(self, root:Node):
        self.root = root

    def weirdSum(self, x:int) -> int:
        return self.weirdSumHelper(self.root, x)

    @staticmethod
    def weirdSumHelper(node:Node, x:int) -> int:
        # Sum of all nodes with child value = x
        if not node:
            return 0

        weirdSum = Tree.weirdSumHelper(node.left, x) + Tree.weirdSumHelper(node.right, x)
        if (node.left and node.left.value == x) or (node.right and node.right.value == x):
            weirdSum += node.value

        return weirdSum


def main():
    root = Tree.Node(10, Tree.Node(7, None, None), Tree.Node(20, None, None))
    tree = Tree(root)
    assert tree.weirdSum(7) == 10
    print("weirdSum test passed")


if __name__ == "__main__":
    main()

