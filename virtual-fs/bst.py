from collections import deque
class BSTNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def _find_node(self, key):
        current = self.root
        while current is not None:
            if key == current.key:
                return current
            if key < current.key:
                current = current.left
            else:
                current = current.right
        return None

    def insert(self, key, value):
        new_node = BSTNode(key, value)
        if self.root is None:
            self.root = new_node
            return True

        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = new_node
                    return True
                current = current.left
            elif key > current.key:
                if current.right is None:
                    current.right = new_node
                    return True
                current = current.right
            else:
                return False

    def search(self, key):
        node = self._find_node(key)
        return node.value if node is not None else None

    def inorder(self):
        result = []
        stack = []
        current = self.root

        while current is not None or stack:
            while current is not None:
                stack.append(current)
                current = current.left
            current = stack.pop()
            result.append(current.value)
            current = current.right

        return result

    def delete(self, key):
        parent = None
        current = self.root

        while current is not None and current.key != key:
            parent = current
            if key < current.key:
                current = current.left
            else:
                current = current.right

        if current is None:
            return False

        # Kasus 0 atau 1 anak
        if current.left is None or current.right is None:
            child = current.left if current.left is not None else current.right
            if parent is None:
                self.root = child
            elif parent.left is current:
                parent.left = child
            else:
                parent.right = child
            return True

        # Kasus 2 anak: cari inorder successor (nilai terkecil di subtree kanan)
        succ_parent = current
        successor = current.right
        while successor.left is not None:
            succ_parent = successor
            successor = successor.left

        current.key = successor.key
        current.value = successor.value

        if succ_parent is current:
            succ_parent.right = successor.right
        else:
            succ_parent.left = successor.right

        return True
    
    def height(self):
        if self.root is None:
            return 0

        queue = deque([self.root])
        height = 0

        while queue:
            level_size = len(queue)
            for _ in range(level_size):
                node = queue.popleft()
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)
            height += 1

        return height