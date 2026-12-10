from hash_table import HashTable

def find_colliding_pair(ht):
    """Cari dua key berbeda yang jatuh di bucket yang sama (collision nyata)."""
    base = "/file0"
    target = ht._index(base)
    i = 1
    while True:
        other = "/file" + str(i)
        if ht._index(other) == target:
            return base, other
        i += 1

# 1. Insert apple -> data tersimpan
def test_insert_apple():
    ht = HashTable()
    ht.put("apple", 10)
    assert len(ht) == 1
    assert ht.contains("apple") is True

# 2. Get apple -> value ditemukan
def test_get_apple():
    ht = HashTable()
    ht.put("apple", 10)
    assert ht.get("apple") == 10

# 3. Get unknown -> default / not found
def test_get_unknown():
    ht = HashTable()
    ht.put("apple", 10)
    assert ht.get("unknown") is None
    assert ht.get("unknown", "kosong") == "kosong"
    assert ht.contains("unknown") is False

# 4. Insert dua key collision -> keduanya bisa ditemukan
def test_collision():
    ht = HashTable()
    k1, k2 = find_colliding_pair(ht)
    ht.put(k1, "satu")
    ht.put(k2, "dua")
    assert ht._index(k1) == ht._index(k2)     # bukti: benar-benar satu bucket
    assert ht.max_chain_length() == 2         # bukti: chain berisi 2 entry
    assert ht.get(k1) == "satu"
    assert ht.get(k2) == "dua"
    assert ht.delete(k1) is True              # hapus kepala chain
    assert ht.get(k1) is None
    assert ht.get(k2) == "dua"                # yang lain tetap aman

# 5. Delete apple -> apple hilang
def test_delete_apple():
    ht = HashTable()
    ht.put("apple", 10)
    assert ht.delete("apple") is True
    assert ht.get("apple") is None
    assert ht.contains("apple") is False
    assert len(ht) == 0
    assert ht.delete("apple") is False        # hapus lagi -> False


# 6. Insert sampai LF > 0.75 -> capacity bertambah
def test_resize_triggered():
    ht = HashTable()                          # kapasitas awal 8
    for i in range(6):                        # 6/8 = 0.75, belum lebih dari 0.75
        ht.put("k" + str(i), i)
    assert ht.capacity == 8
    ht.put("k6", 6)                           # 7/8 = 0.875 > 0.75 -> resize
    assert ht.capacity == 16
    assert ht.load_factor <= 0.75


# 7. Get setelah resize -> seluruh data tetap ditemukan
def test_get_after_resize():
    ht = HashTable()
    for i in range(1000):
        ht.put("k" + str(i), i)
    assert ht.capacity > 8
    assert len(ht) == 1000
    for i in range(1000):
        assert ht.get("k" + str(i)) == i


if __name__ == "__main__":
    tests = [
        test_insert_apple,
        test_get_apple,
        test_get_unknown,
        test_collision,
        test_delete_apple,
        test_resize_triggered,
        test_get_after_resize,
    ]
    for t in tests:
        t()
        print("PASS", t.__name__)
    print("Semua tes lulus")
