from bst import BST

# TEST 1: INSERT
bst = BST()

assert bst.insert("laporan.txt", "Laporan")
assert bst.insert("algoritma.py", "Algoritma")
assert bst.insert("tugas.pdf", "Tugas")

print("Test insert: PASS")

# TEST 2: DUPLICATE
assert bst.insert("laporan.txt", "Duplikat") is False

print("Test duplicate: PASS")

# TEST 3: SEARCH
assert bst.search("laporan.txt") == "Laporan"
assert bst.search("tidakada.txt") is None

print("Test search: PASS")

# TEST 4: INORDER
result = bst.inorder()
expected = ["Algoritma", "Laporan", "Tugas"]
assert result == expected

print("Test inorder: PASS")

# TEST 5: DELETE
# 5a. Leaf (0 anak)
assert bst.delete("algoritma.py")
assert bst.search("algoritma.py") is None
assert bst.inorder() == ["Laporan", "Tugas"]

# 5b. 1 anak (root)
assert bst.delete("laporan.txt")
assert bst.search("laporan.txt") is None
assert bst.inorder() == ["Tugas"]

# 5c. 2 anak (root)
bst2 = BST()
bst2.insert("m.txt", "M")
bst2.insert("b.txt", "B")
bst2.insert("z.txt", "Z")

assert bst2.delete("m.txt")
assert bst2.search("m.txt") is None
assert bst2.inorder() == ["B", "Z"]

# 5d. 1 anak (bukan root)
bst3 = BST()
bst3.insert("m.txt", "M")
bst3.insert("b.txt", "B")
bst3.insert("a.txt", "A")
bst3.insert("z.txt", "Z")

assert bst3.delete("b.txt")
assert bst3.search("b.txt") is None
assert bst3.inorder() == ["A", "M", "Z"]

# 5e. Data tidak ada pada BST yang berisi data
assert bst3.delete("tidakada.txt") is False

print("Test delete: PASS")

# TEST 6: EMPTY BST
bst4 = BST()

assert bst4.delete("tidakada.txt") is False
assert bst4.search("tidakada.txt") is None
assert bst4.inorder() == []

print("Test empty BST: PASS")

# TEST 7: HEIGHT
b_height = BST()
assert b_height.height() == 0  # BST kosong

b_height.insert("m.txt", "M")
assert b_height.height() == 1  # Hanya root

b_height.insert("b.txt", "B")
b_height.insert("z.txt", "Z")
assert b_height.height() == 2  # Root + 1 level anak

b_height.insert("a.txt", "A")
assert b_height.height() == 3  # Jalur terpanjang m -> b -> a (3 node)

print("Test height: PASS")

# TEST 8: SKEWED BST HEIGHT
bst_skewed = BST()
bst_skewed.insert("a", "A")
bst_skewed.insert("b", "B")
bst_skewed.insert("c", "C")
bst_skewed.insert("d", "D")

assert bst_skewed.height() == 4

print("Test skewed BST height: PASS")
print("\nSemua pengujian berhasil!")