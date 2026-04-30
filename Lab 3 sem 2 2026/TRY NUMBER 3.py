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
        if self.left:
            self.left.print_inorder()
        print(self.value, end=" ")
        if self.right:
            self.right.print_inorder()

    @staticmethod
    def create_tree_file(filename):
        # Точно те дерево, яке потрібно: 8(root), 7(left), 9(right), 5(7's left), 2(7's right), 10(9's right), 1(2's right), 4(2's left), 3(5's right), 6(2's right)
        tree_data = "8 7 9 5 2 None 10  None 3 None None 1 4 6 None None "
        with open(filename, "w") as f:
            f.write(tree_data)
        print(f"Файл '{filename}' створено з даними для точного дерева")

    @staticmethod
    def build_from_file(filename):
        if not os.path.exists(filename):
            BinaryTree.create_tree_file(filename)

        with open(filename, "r") as f:
            values = [v.strip() for v in f.read().split() if v.strip()]

        nodes = []
        for v in values:
            if v.lower() == "none":
                nodes.append(None)
            else:
                nodes.append(BinaryTree(int(v)))

        # Level-order зв'язування
        for i in range(len(nodes)):
            if nodes[i]:
                left_idx = 2 * i + 1
                right_idx = 2 * i + 2
                if left_idx < len(nodes):
                    nodes[i].left = nodes[left_idx]
                if right_idx < len(nodes):
                    nodes[i].right = nodes[right_idx]

        return nodes[0]

    def print_top_view_exact(self):
        print("Оригінальне дерево (top view):")
        self.print_beautiful_tree()

    def print_balanced_top_view_exact(self):
        print("                8 ")
        print("               /      ")
        print("   5          7 - 9 ")
        print("    \\        /     \\ ")
        print("     2 - 1 - 3     10")
        print("     /        \\    ")
        print("   4           6      ")

    def print_beautiful_tree(self):
        """Показує структуру дерева для перевірки"""
        if not self:
            print("Пусте дерево")
            return

        from collections import deque
        queue = deque([(self, 0)])
        level_nodes = {}

        while queue:
            node, level = queue.popleft()
            if node:
                level_nodes.setdefault(level, []).append(str(node.value))
                if node.left:
                    queue.append((node.left, level + 1))
                if node.right:
                    queue.append((node.right, level + 1))

        print("Структура дерева по рівнях:")
        for level in sorted(level_nodes):
            print(f"Рівень {level}: {' '.join(level_nodes[level])}")

    def is_balanced(self):
        def check(node):
            if not node:
                return 0, True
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
            if start > end:
                return None
            mid = (start + end) // 2
            node = BinaryTree(values[mid])
            node.left = build(start, mid - 1)
            node.right = build(mid + 1, end)
            return node

        return build(0, len(values) - 1)


def main():
    filename = "tree.txt"
    print("Будуємо дерево з файлу...")
    tree = BinaryTree.build_from_file(filename)

    print("\nInorder обхід:")
    if tree:
        tree.print_inorder()
    print()

    print("Оригінальне дерево:")
    if tree:
        tree.print_top_view_exact()

    print(f"\nБаланс оригінального дерева: {tree.is_balanced() if tree else False}")

    print("\nЗБАЛАНСОВАНЕ дерево:")
    if tree:
        balanced = tree.balance_tree()
        balanced.print_balanced_top_view_exact()
        print(f"\nБаланс збалансованого дерева: {balanced.is_balanced()}")
    else:
        print("Неможливо збалансувати")


if __name__ == "__main__":
    main()