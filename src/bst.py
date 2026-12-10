class BSTNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None
    def insert (self, key, value):
        new_node =  BSTNode (key, value)
        if self.root is None:
            self.root =  new_node
            return

        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left =  new_node
                    return
                current = current.left
            elif key > current.key:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right
            else:
                current.value = value
                return
