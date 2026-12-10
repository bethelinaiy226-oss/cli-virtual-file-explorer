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

# TEST 5: DELETE (3 jenis node)
# 5a. Node tanpa anak (leaf): hapus "algoritma.py"
assert bst.delete("algoritma.py")
assert bst.search("algoritma.py") is None
assert bst.inorder() == ["Laporan", "Tugas"]

# 5b. Node dengan 1 anak: hapus "laporan.txt" (tersisa anak kanan "tugas.pdf")
assert bst.delete("laporan.txt")
assert bst.search("laporan.txt") is None
assert bst.inorder() == ["Tugas"]

# 5c. Node dengan 2 anak: hapus root "m.txt" yang punya anak kiri & kanan
bst2 = BST()
bst2.insert("m.txt", "M")
bst2.insert("b.txt", "B")
bst2.insert("z.txt", "Z")
assert bst2.delete("m.txt")
assert bst2.search("m.txt") is None
assert bst2.inorder() == ["B", "Z"]

print("Test delete: PASS")
print("\nSemua pengujian awal berhasil!")
