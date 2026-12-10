class _Entry:
    """Satu key di dalam node, plus penanda lazy deletion."""

    def __init__(self, key):
        self.key = key            # tuple (size, node_id)
        self.deleted = False


class _BTreeNode:
    def __init__(self, leaf):
        self.leaf = leaf
        self.entries = []         # urut naik berdasarkan key
        self.children = []        # jika bukan daun: len(children) == len(entries) + 1


class BTree:
    def __init__(self, order=3):
        if order < 3:
            raise ValueError("order minimal 3")
        self.order = order                  # maks jumlah anak per node
        self.max_keys = order - 1
        self.root = _BTreeNode(leaf=True)
        self.last_visited = 0               # jumlah node dikunjungi operasi terakhir
        self._live_count = 0                # jumlah entry yang belum dihapus

    def __len__(self):
        return self._live_count

    # ---------- insert ----------
    def insert(self, size, node_id):
        entry = _Entry((size, node_id))
        result = self._insert(self.root, entry)
        if result is not None:                       # root ikut terbelah -> pohon naik 1 level
            median, right = result
            new_root = _BTreeNode(leaf=False)
            new_root.entries = [median]
            new_root.children = [self.root, right]
            self.root = new_root

    def _insert(self, node, entry):
        """Return None, atau (median, right_node) jika node ini terbelah."""
        i = 0
        while i < len(node.entries) and node.entries[i].key < entry.key:
            i += 1

        if i < len(node.entries) and node.entries[i].key == entry.key:
            if node.entries[i].deleted:              # key lama yang ditandai hapus: hidupkan lagi
                node.entries[i].deleted = False
                self._live_count += 1
            return None

        if node.leaf:
            node.entries.insert(i, entry)
            self._live_count += 1
        else:
            result = self._insert(node.children[i], entry)
            if result is not None:
                median, right = result
                node.entries.insert(i, median)
                node.children.insert(i + 1, right)

        if len(node.entries) > self.max_keys:
            return self._split(node)
        return None

    def _split(self, node):
        mid = len(node.entries) // 2
        median = node.entries[mid]

        right = _BTreeNode(leaf=node.leaf)
        right.entries = node.entries[mid + 1:]
        node.entries = node.entries[:mid]
        if not node.leaf:
            right.children = node.children[mid + 1:]
            node.children = node.children[:mid + 1]
        return median, right

    # ---------- search & delete (lazy) ----------
    def _find_entry(self, size, node_id):
        key = (size, node_id)
        node = self.root
        self.last_visited = 0
        while node is not None:
            self.last_visited += 1
            i = 0
            while i < len(node.entries) and node.entries[i].key < key:
                i += 1
            if i < len(node.entries) and node.entries[i].key == key:
                return node.entries[i]
            node = None if node.leaf else node.children[i]
        return None

    def contains(self, size, node_id):
        entry = self._find_entry(size, node_id)
        return entry is not None and not entry.deleted

    def delete(self, size, node_id):
        """Lazy: hanya menandai. Return True jika ada entry hidup yang ditandai."""
        entry = self._find_entry(size, node_id)
        if entry is None or entry.deleted:
            return False
        entry.deleted = True
        self._live_count -= 1
        return True

    # ---------- range search ----------
    def range_search(self, low, high):
        """Semua (size, node_id) dengan low <= size <= high (inklusif), urut naik."""
        self.last_visited = 0
        result = []
        if low <= high:
            self._range(self.root, low, high, result)
        return result

    def _range(self, node, low, high, out):
        self.last_visited += 1
        for i, entry in enumerate(node.entries):
            size = entry.key[0]
            # anak ke-i berisi key < entry ini; hanya relevan jika size entry >= low
            if not node.leaf and size >= low:
                self._range(node.children[i], low, high, out)
            if size > high:
                return                        # sisanya pasti lebih besar dari high
            if size >= low and not entry.deleted:
                out.append(entry.key)
        if not node.leaf:
            self._range(node.children[-1], low, high, out)

    # ---------- helper untuk tes & eksperimen ----------
    def height(self):
        h, node = 1, self.root
        while not node.leaf:
            node = node.children[0]
            h += 1
        return h

    def validate(self):
        """Periksa semua invarian B-tree. Raise AssertionError jika ada yang salah."""
        min_keys = (self.order + 1) // 2 - 1     # ceil(m/2) - 1
        leaf_depths = []

        def check(node, depth, lo, hi, is_root):
            keys = [e.key for e in node.entries]
            assert keys == sorted(keys), "key dalam node tidak urut"
            assert len(keys) <= self.max_keys, "node kelebihan key"
            if not is_root:
                assert len(keys) >= min_keys, "node kekurangan key"
            for k in keys:
                assert lo is None or k > lo, "key melanggar batas bawah"
                assert hi is None or k < hi, "key melanggar batas atas"
            if node.leaf:
                assert node.children == []
                leaf_depths.append(depth)
            else:
                assert len(node.children) == len(keys) + 1, "jumlah anak salah"
                bounds = [lo] + keys + [hi]
                for i, child in enumerate(node.children):
                    check(child, depth + 1, bounds[i], bounds[i + 1], False)

        check(self.root, 1, None, None, True)
        assert len(set(leaf_depths)) <= 1, "daun tidak sama dalam"
