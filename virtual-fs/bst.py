class _BSTNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self._size = 0
        self.last_visited = 0      # jumlah node yang dikunjungi operasi terakhir

    def __len__(self):
        return self._size

    # ---------- pencarian dasar ----------
    def _locate(self, key):
        """Return (parent, node); node None jika key tidak ada."""
        self.last_visited = 0
        parent = None
        node = self.root
        while node is not None:
            self.last_visited += 1
            if key == node.key:
                return parent, node
            parent = node
            node = node.left if key < node.key else node.right
        return parent, None

    def search(self, key, default=None):
        _, node = self._locate(key)
        return default if node is None else node.value

    def contains(self, key):
        return self._locate(key)[1] is not None

    # ---------- insert ----------
    def insert(self, key, value):
        """True jika disisipkan, False jika key sudah ada."""
        parent, node = self._locate(key)
        if node is not None:
            return False
        new_node = _BSTNode(key, value)
        if parent is None:
            self.root = new_node
        elif key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node
        self._size += 1
        return True

    # ---------- delete ----------
    def delete(self, key):
        """True jika berhasil, False jika key tidak ada."""
        parent, node = self._locate(key)
        if node is None:
            return False

        if node.left is not None and node.right is not None:
            # dua anak: salin isi successor (min subtree kanan), lalu hapus successor
            succ_parent, succ = node, node.right
            while succ.left is not None:
                succ_parent, succ = succ, succ.left
            node.key, node.value = succ.key, succ.value
            parent, node = succ_parent, succ

        child = node.left if node.left is not None else node.right
        self._replace_child(parent, node, child)
        self._size -= 1
        return True

    def _replace_child(self, parent, old, new):
        if parent is None:
            self.root = new
        elif parent.left is old:
            parent.left = new
        else:
            parent.right = new

    # ---------- traversal ----------
    def inorder(self):
        """List (key, value) terurut naik berdasarkan key."""
        result = []
        stack = []
        node = self.root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            result.append((node.key, node.value))
            node = node.right
        return result

    # ---------- helper tes & eksperimen ----------
    def height(self):
        """Jumlah level (pohon kosong = 0, satu node = 1)."""
        if self.root is None:
            return 0
        best = 0
        stack = [(self.root, 1)]
        while stack:
            node, depth = stack.pop()
            best = max(best, depth)
            if node.left is not None:
                stack.append((node.left, depth + 1))
            if node.right is not None:
                stack.append((node.right, depth + 1))
        return best

    def validate(self):
        keys = [k for k, _ in self.inorder()]
        assert len(keys) == self._size, "ukuran tidak cocok"
        for i in range(1, len(keys)):
            assert keys[i - 1] < keys[i], "urutan inorder salah"
