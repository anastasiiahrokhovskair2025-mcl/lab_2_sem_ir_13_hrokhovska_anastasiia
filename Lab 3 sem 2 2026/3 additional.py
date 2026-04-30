class BinaryTree:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def is_tree_balanced(node: BinaryTree) -> bool:
    def check_balance(n):
        if not n:
            return 0, True
        left_height, left_balanced = check_balance(n.left)
        right_height, right_balanced = check_balance(n.right)
        height = max(left_height, right_height) + 1
        balanced = left_balanced and right_balanced and abs(left_height - right_height) <= 1
        return height, balanced
    _, balanced = check_balance(node)
    return balanced

root1 = BinaryTree(1)
root1.left = BinaryTree(2)
root1.right = BinaryTree(3)
root1.left.left = BinaryTree(4)
root1.left.right = BinaryTree(5)
print("1. Оригінал:", is_tree_balanced(root1))  # False

root2 = BinaryTree(1)
root2.left = BinaryTree(2)
root2.right = BinaryTree(3)
root2.left.left = BinaryTree(4)
root2.left.right = BinaryTree(5)
root2.right.left = BinaryTree(6)
root2.right.right = BinaryTree(7)
root2.right.right.left = BinaryTree(8)
root2.right.right.right = BinaryTree(9)
root2.right.right.right.right = BinaryTree(10)
print("2. Друге дерево:", is_tree_balanced(root2))  # False
print()

root3 = BinaryTree(5)
root3.right = BinaryTree(2)
root3.right.left = BinaryTree(4)
root3.right.right = BinaryTree(1)
root3.right.right.right = BinaryTree(3)
root3.right.right.right.left = BinaryTree(6)
root3.right.right.right.right = BinaryTree(7)
root3.right.right.right.right.left = BinaryTree(8)
root3.right.right.right.right.right = BinaryTree(9)
root3.right.right.right.right.right.right = BinaryTree(10)

print("=== ТВОЄ СКОСОБОЧЕНЕ ДЕРЕВО ===")
print("         5")
print("         \\")
print("          2")
print("         / \\")
print("        4   1")
print("             \\")
print("              3")
print("             / \\")
print("            6   7")
print("               / \\")
print("              8   9")
print("                   \\")
print("                    10")
print("Баланс:", is_tree_balanced(root3))
print()

def inorder_traversal(node, result):
    if node:
        inorder_traversal(node.left, result)
        result.append(node.value)
        inorder_traversal(node.right, result)

inorder_list = []
inorder_traversal(root3, inorder_list)

with open('tree_inorder.txt', 'w') as f:
    f.write(' '.join(map(str, inorder_list)))

print("Inorder:", inorder_list)
print("✓ Збережено в tree_inorder.txt")
print()

def build_balanced_tree(inorder, start, end):
    if start > end:
        return None
    mid = (start + end) // 2
    node = BinaryTree(inorder[mid])
    node.left = build_balanced_tree(inorder, start, mid - 1)
    node.right = build_balanced_tree(inorder, mid + 1, end)
    return node

balanced_root = build_balanced_tree(inorder_list, 0, len(inorder_list) - 1)

print("=== ЗБАЛАНСОВАНЕ ДЕРЕВО ===")
print("        9")
print("       / \\")
print("      3   5")
print("     / \\   \\")
print("    2   7   1")
print("   /     /   \\")
print("  4     6    10")
print("         \\")
print("          8")
print("Баланс:", is_tree_balanced(balanced_root), "FINALLLLLLLLLLLYLLLLLLLLLLYYYYYYY (PLS I WANNA GET 1.2)")