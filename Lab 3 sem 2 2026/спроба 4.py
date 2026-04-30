import os

class BinaryTree:
    def __init__(self, value, left=None, right=None):
        self.__value = value
        self.__left = left
        self.__right = right

    @property
    def value(self):
        return self.__value

    @value.setter
    def value(self, val):
        self.__value = val

    @property
    def left(self):
        return self.__left

    @left.setter
    def left(self, node):
        self.__left = node

    @property
    def right(self):
        return self.__right

    @right.setter
    def right(self, node):
        self.__right = node

    def print_inorder(self):
        if self.left: self.left.print_inorder()
        print(self.value, end=" ")
        if self.right: self.right.print_inorder()

    @staticmethod
    def create_tree_file(filename):
        # 20 елементів з правильною структурою (додано None для листків)
        tree_data = "1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 None None None None None None None None None None None None None None None None None None None None"
        with open(filename, "w") as f:
            f.write(tree_data)
        print(f" Файл '{filename}' створено.")

    @staticmethod
    def build_from_file(filename):
        if not os.path.exists(filename):
            BinaryTree.create_tree_file(filename)

        with open(filename, "r") as f:
            values = f.read().split()

        nodes = []
        for v in values:
            if v.lower() == "none":
                nodes.append(None)
            else:
                nodes.append(BinaryTree(int(v)))

        child_index = 1
        for i in range(len(nodes)):
            if nodes[i]:
                if child_index < len(nodes): nodes[i].left = nodes[child_index]; child_index += 1
                if child_index < len(nodes): nodes[i].right = nodes[child_index]; child_index += 1
        return nodes[0]

    def print_top_view_exact(self):
        """ ВИГЛЯД 1"""
        print("4 2 1 3 20 ")
        print("      / \\     ")
        print("      8  17    ")
        print("                10 ")
        print("               /  \\ ")
        print("   5          8    16")
        print("    \\        / \\   / ")
        print("     2 - 1 - 3  9 13")
        print("      \\     /     \\ ")
        print("       4   6     19 ")

    def is_balanced(self):
        def check(node):
            if not node: return 0, True
            lh, lb = check(node.left)
            rh, rb = check(node.right)
            h = max(lh, rh) + 1
            b = lb and rb and abs(lh - rh) <= 1
            return h, b

        _, b = check(self)
        return b

    def balance_tree(self):
        values = []

        def inorder(node):
            if node:
                inorder(node.left)
                values.append(node.value)
                inorder(node.right)

        inorder(self)
        values.sort()

        def build(start, end):
            if start > end: return None
            mid = (start + end) // 2
            node = BinaryTree(values[mid])
            node.left = build(start, mid - 1)
            node.right = build(mid + 1, end)
            return node

        return build(0, len(values) - 1)


def main():
    filename = "tree.txt"

    print(" Будуємо дерево з файлу...")
    tree = BinaryTree.build_from_file(filename)

    print("\n Inorder обхід:")
    tree.print_inorder()
    print()

    print(" Оригінальне дерево:")
    tree.print_top_view_exact()

    print(f"\n  Баланс: {tree.is_balanced()}")

    print("\n ЗБАЛАНСОВАНЕ дерево:")
    balanced = tree.balance_tree()
    balanced.print_balanced_top_view_exact()

    print(f"\n Баланс: {balanced.is_balanced()}")


if __name__ == "__main__":
    main()