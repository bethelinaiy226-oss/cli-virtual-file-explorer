import os
import random
import sys

_CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
_ROOT_DIR = os.path.dirname(_CURRENT_DIR)
for _path in (_CURRENT_DIR, _ROOT_DIR):
    if _path not in sys.path:
        sys.path.insert(0, _path)

from bst import BST


def keys_of(tree):
    return [k for k, _ in tree.inorder()]


def test_empty():
    t = BST()
    assert len(t) == 0
    assert t.search("a") is None
    assert t.inorder() == []
    assert t.height() == 0
    assert t.delete("a") is False


def test_insert_search():
    t = BST()
    for name in ["m", "c", "x", "a", "e"]:
        assert t.insert(name, name.upper()) is True
    assert t.search("e") == "E"
    assert t.search("zzz") is None
    assert len(t) == 5


def test_duplicate_rejected():
    t = BST()
    assert t.insert("a", 1) is True
    assert t.insert("a", 2) is False
    assert t.search("a") == 1
    assert len(t) == 1


def test_inorder_sorted():
    t = BST()
    for name in ["m", "c", "x", "a", "e", "z", "b"]:
        t.insert(name, 0)
    assert keys_of(t) == ["a", "b", "c", "e", "m", "x", "z"]


def test_delete_leaf_one_child_two_children_root():
    t = BST()
    for name in ["m", "c", "x", "a", "e", "z", "d"]:
        t.insert(name, 0)
    assert t.delete("a") is True            # daun
    assert t.delete("e") is True            # satu anak (d)
    assert t.delete("c") is True            # tersisa satu anak
    assert t.delete("m") is True            # root, dua anak
    assert keys_of(t) == ["d", "x", "z"]
    t.validate()
    assert t.delete("m") is False


def test_delete_everything():
    t = BST()
    names = ["k" + str(i) for i in range(50)]
    for n in names:
        t.insert(n, 0)
    for n in names:
        assert t.delete(n) is True
        t.validate()
    assert len(t) == 0 and t.root is None


def test_sorted_insert_is_degenerate_and_safe():
    t = BST()
    for i in range(1000):
        t.insert("file%04d" % i, i)
    assert t.height() == 1000               # pohon miring; tidak boleh crash
    assert len(t.inorder()) == 1000
    assert t.search("file0999") == 999
    assert t.last_visited == 1000


def test_random_ops_match_oracle():
    rnd = random.Random(1)
    t = BST()
    oracle = []                              # list terurut sebagai pembanding
    for _ in range(3000):
        name = "n" + str(rnd.randint(0, 200))
        if rnd.random() < 0.6:
            added = t.insert(name, name)
            if name not in oracle:
                oracle.append(name)
                oracle.sort()
                assert added is True
            else:
                assert added is False
        else:
            removed = t.delete(name)
            assert removed == (name in oracle)
            if name in oracle:
                oracle.remove(name)
        assert len(t) == len(oracle)
    assert keys_of(t) == oracle
    t.validate()


if __name__ == "__main__":
    try:
        import run_tests
        run_tests.run_module("test_bst")
    except (ImportError, AttributeError):
        for name, fn in sorted(globals().items()):
            if name.startswith("test_") and callable(fn):
                fn()
        print("Semua tes BST lulus")
        
