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
    def search (self, key):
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
    
