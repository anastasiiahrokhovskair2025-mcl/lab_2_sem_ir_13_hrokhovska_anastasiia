class BinaryTree:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def is_tree_balanced(node: BinaryTree) -> bool:
    # Функція рекурсивно обчислює висоту та перевіряє баланс
    def check_balance(n):
        if not n:
            return 0, True  # висота 0, збалансоване
        left_height, left_balanced = check_balance(n.left)
        right_height, right_balanced = check_balance(n.right)
        height = max(left_height, right_height) + 1
        balanced = left_balanced and right_balanced and abs(left_height - right_height) <= 1
        return height, balanced

    _, balanced = check_balance(node)
    return balanced

# Приклад використання
# Створимо дерево:
#      1
#     / \
#    2   3
#   / \
#  4   5

root = BinaryTree(1)
root.left = BinaryTree(2)
root.right = BinaryTree(3)
root.left.left = BinaryTree(4)
root.left.right = BinaryTree(5)

print(is_tree_balanced(root))  # Виведе: True