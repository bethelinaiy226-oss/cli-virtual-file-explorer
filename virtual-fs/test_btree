import random
from btree import BTree

ORDERS = [3, 4, 5, 16, 128]


def brute_range(items, deleted, low, high):
    return sorted(k for k in items if low <= k[0] <= high and k not in deleted)


def build(order, n, max_size, seed):
    rnd = random.Random(seed)
    tree = BTree(order)
    items = []
    for node_id in range(n):
        size = rnd.randint(0, max_size)      # sengaja banyak size kembar
        tree.insert(size, node_id)
        items.append((size, node_id))
    return tree, items, rnd


def test_empty_tree():
    for order in ORDERS:
        tree = BTree(order)
        assert tree.range_search(0, 100) == []
        assert len(tree) == 0
        tree.validate()


def test_split_and_validate():
    for order in ORDERS:
        tree, items, _ = build(order, 2000, 500, seed=order)
        tree.validate()
        assert len(tree) == 2000


def test_contains():
    for order in ORDERS:
        tree, items, _ = build(order, 300, 100, seed=1)
        for size, node_id in items:
            assert tree.contains(size, node_id)
        assert not tree.contains(999, 999)


def test_range_search_matches_bruteforce():
    for order in ORDERS:
        tree, items, rnd = build(order, 1500, 300, seed=7)
        for _ in range(200):
            low = rnd.randint(0, 300)
            high = rnd.randint(low, 300)
            assert tree.range_search(low, high) == brute_range(items, set(), low, high), \
                "order " + str(order)


def test_range_edges():
    tree = BTree(3)
    for i, s in enumerate([10, 20, 20, 30, 40]):
        tree.insert(s, i)
    assert tree.range_search(20, 20) == [(20, 1), (20, 2)]      # inklusif + size kembar
    assert tree.range_search(10, 40) == [(10, 0), (20, 1), (20, 2), (30, 3), (40, 4)]
    assert tree.range_search(41, 100) == []
    assert tree.range_search(0, 9) == []
    assert tree.range_search(30, 20) == []                       # low > high


def test_lazy_delete():
    for order in ORDERS:
        tree, items, rnd = build(order, 1000, 200, seed=3)
        deleted = set()
        for key in items:
            if rnd.random() < 0.4:
                assert tree.delete(*key) is True
                deleted.add(key)
        assert tree.delete(*items[0]) is (items[0] not in deleted)   # hapus ulang -> False
        assert len(tree) == 1000 - len(deleted)
        for _ in range(100):
            low = rnd.randint(0, 200)
            high = rnd.randint(low, 200)
            assert tree.range_search(low, high) == brute_range(items, deleted, low, high)
        tree.validate()


def test_visited_nodes_counted():
    tree, _, _ = build(3, 1000, 1000, seed=5)
    tree.range_search(100, 200)
    assert tree.last_visited > 0


if __name__ == "__main__":
    tests = [
        test_empty_tree, test_split_and_validate, test_contains,
        test_range_search_matches_bruteforce, test_range_edges,
        test_lazy_delete, test_visited_nodes_counted,
    ]
    for t in tests:
        t()
        print("PASS", t.__name__)
    print("Semua tes lulus")
