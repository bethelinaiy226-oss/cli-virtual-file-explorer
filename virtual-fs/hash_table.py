class HashTable:
    """Hash table dengan chaining. Resize (2x) saat load factor > 0.75."""

    INITIAL_CAPACITY = 8
    MAX_LOAD_FACTOR = 0.75

    def __init__(self, capacity=INITIAL_CAPACITY):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]  # list of list of [key, value]
        self._size = 0

    # ---------- hash function (djb2) ----------
    @staticmethod
    def _hash(key):
        h = 5381
        for ch in key:
            h = (h * 33 + ord(ch)) & 0xFFFFFFFF  # jaga tetap 32-bit
        return h

    def _index(self, key):
        return self._hash(key) % self._capacity

    # ---------- operasi utama ----------
    def put(self, key, value):
        """Insert, atau update jika key sudah ada."""
        bucket = self._buckets[self._index(key)]
        for entry in bucket:
            if entry[0] == key:
                entry[1] = value
                return
        bucket.append([key, value])
        self._size += 1
        if self.load_factor() > self.MAX_LOAD_FACTOR:
            self._resize(self._capacity * 2)

    def get(self, key, default=None):
        for k, v in self._buckets[self._index(key)]:
            if k == key:
                return v
        return default

    def contains(self, key):
        sentinel = object()
        return self.get(key, sentinel) is not sentinel

    def delete(self, key):
        """Return True jika key ditemukan dan dihapus."""
        bucket = self._buckets[self._index(key)]
        for i, entry in enumerate(bucket):
            if entry[0] == key:
                bucket.pop(i)
                self._size -= 1
                return True
        return False

    # ---------- helper ----------
    def load_factor(self):
        return self._size / self._capacity

    def _resize(self, new_capacity):
        old_buckets = self._buckets
        self._capacity = new_capacity
        self._buckets = [[] for _ in range(new_capacity)]
        self._size = 0
        for bucket in old_buckets:
            for k, v in bucket:
                self.put(k, v)  # rehash ke posisi baru

    def __len__(self):
        return self._size

    def items(self):
        for bucket in self._buckets:
            for k, v in bucket:
                yield k, v

    def max_chain_length(self):
        longest = 0
        for head in self._buckets:
            length = 0
            node = head
            while node is not None:
                length += 1
                node = node.next
            longest = max(longest, length)
        return longest

    def keys(self):
        result = []
        for head in self._buckets:
            node = head
            while node is not None:
                result.append(node.key)
                node = node.next
        return result
