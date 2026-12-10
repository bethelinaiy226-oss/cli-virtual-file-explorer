class BSTNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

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
        current = self.root
        while current is not None:
            if key == current.key:
                return current.value
            if key < current.key:
                current = current.left
            else:
                current = current.right
        return None

    def inorder(self):
        result = []

        def _traverse(node):
            if node is None:
                return
            _traverse(node.left)
            result.append(node.value)
            _traverse(node.right)

        _traverse(self.root)
        return result

    def delete(self, key):
        if self.search(key) is None:
            return False
        self.root = self._delete_rec(self.root, key)
        return True

    def _delete_rec(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete_rec(node.left, key)
        elif key > node.key:
            node.right = self._delete_rec(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            successor = node.right
            while successor.left is not None:
                successor = successor.left

            node.key = successor.key
            node.value = successor.value
            node.right = self._delete_rec(node.right, successor.key)

        return node
