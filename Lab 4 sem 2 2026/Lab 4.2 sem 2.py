class Node:
    def __init__(self, value, priority):
        self.value = value
        self.priority = priority

        self.left = None
        self.right = None
        self.parent = None

        self.color = "red"


class RedBlackPriorityQueue:

    def __init__(self):
        self.root = None


    # Лівий поворот
    def left_rotate(self, x):
        y = x.right
        x.right = y.left

        if y.left:
            y.left.parent = x

        y.parent = x.parent

        if not x.parent:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x
        x.parent = y


    # Правий поворот
    def right_rotate(self, x):
        y = x.left
        x.left = y.right

        if y.right:
            y.right.parent = x

        y.parent = x.parent

        if not x.parent:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y

        y.right = x
        x.parent = y


    # Вставка
    def insert(self, value, priority):

        new_node = Node(value, priority)

        parent = None
        current = self.root

        while current:
            parent = current
            if new_node.priority < current.priority:
                current = current.left
            else:
                current = current.right

        new_node.parent = parent

        if not parent:
            self.root = new_node
        elif new_node.priority < parent.priority:
            parent.left = new_node
        else:
            parent.right = new_node

        self.fix_insert(new_node)


    # Виправлення властивостей червоно-чорного дерева
    def fix_insert(self, node):

        while node.parent and node.parent.color == "red":

            if node.parent == node.parent.parent.left:

                uncle = node.parent.parent.right

                if uncle and uncle.color == "red":

                    node.parent.color = "black"
                    uncle.color = "black"
                    node.parent.parent.color = "red"
                    node = node.parent.parent

                else:

                    if node == node.parent.right:
                        node = node.parent
                        self.left_rotate(node)

                    node.parent.color = "black"
                    node.parent.parent.color = "red"
                    self.right_rotate(node.parent.parent)

            else:

                uncle = node.parent.parent.left

                if uncle and uncle.color == "red":

                    node.parent.color = "black"
                    uncle.color = "black"
                    node.parent.parent.color = "red"
                    node = node.parent.parent

                else:

                    if node == node.parent.left:
                        node = node.parent
                        self.right_rotate(node)

                    node.parent.color = "black"
                    node.parent.parent.color = "red"
                    self.left_rotate(node.parent.parent)

        self.root.color = "black"


    # Пошук елемента з найбільшим пріоритетом
    def maximum(self, node):
        while node.right:
            node = node.right
        return node


    # Видалення елемента з найбільшим пріоритетом
    def pop_max(self):

        if not self.root:
            return None

        node = self.maximum(self.root)
        value = node.value
        priority = node.priority

        self.delete_node(node)

        return value, priority


    # Перегляд черги
    def peek(self):

        if not self.root:
            return None

        node = self.maximum(self.root)
        return node.value, node.priority


    # Просте видалення вузла
    def delete_node(self, node):

        if node.parent:

            if node == node.parent.left:
                node.parent.left = None
            else:
                node.parent.right = None

        else:
            self.root = None


    # Вивід дерева (inorder)
    def print_queue(self, node):

        if node:

            self.print_queue(node.left)
            print(node.value, node.priority)
            self.print_queue(node.right)


# приклад використання

if __name__ == "__main__":

    pq = RedBlackPriorityQueue()

    pq.insert("task1", 3)
    pq.insert("task2", 7)
    pq.insert("task3", 1)
    pq.insert("task4", 10)

    print("Перегляд:", pq.peek())

    print("Видалення:", pq.pop_max())

    print("Черга:")
    pq.print_queue(pq.root)