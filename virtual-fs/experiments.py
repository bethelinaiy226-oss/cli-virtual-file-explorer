import math
import random
import sys
import os

_CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
_ROOT_DIR = os.path.dirname(_CURRENT_DIR)
for _path in (_CURRENT_DIR, _ROOT_DIR):
    if _path not in sys.path:
        sys.path.insert(0, _path)

from bst import BST
from btree import BTree



def measure_bst(names):
    tree = BST()
    insert_visits = 0
    for name in names:
        tree.insert(name, name)
        insert_visits += tree.last_visited
    search_visits = 0
    worst_search = 0
    for name in names:
        tree.search(name)
        search_visits += tree.last_visited
        worst_search = max(worst_search, tree.last_visited)
    n = len(names)
    return {
        "height": tree.height(),
        "avg_insert": insert_visits / n,
        "avg_search": search_visits / n,
        "worst_search": worst_search,
        "total_insert": insert_visits,
    }


def experiment_1(n=1000, trials=20):
    names = ["file%04d" % i for i in range(1, n + 1)]
    sorted_result = measure_bst(names)

    random_results = []
    for seed in range(trials):
        shuffled = list(names)
        random.Random(seed).shuffle(shuffled)
        random_results.append(measure_bst(shuffled))

    def avg(key):
        return sum(r[key] for r in random_results) / trials

    print("=== Eksperimen 1: BST, n = %d nama ===" % n)
    print("log2(n) = %.1f  (tinggi ideal ~ %d)" % (math.log2(n), math.ceil(math.log2(n + 1))))
    print("%-10s | %-7s | %-18s | %-18s | %-12s" %
          ("Urutan", "Tinggi", "Rata2 node/insert", "Rata2 node/search", "Search terburuk"))
    print("%-10s | %-7d | %-18.1f | %-18.1f | %-12d" %
          ("terurut", sorted_result["height"], sorted_result["avg_insert"],
           sorted_result["avg_search"], sorted_result["worst_search"]))
    print("%-10s | %-7.1f | %-18.1f | %-18.1f | %-12.1f" %
          ("acak(avg%d)" % trials, avg("height"), avg("avg_insert"),
           avg("avg_search"), avg("worst_search")))
    print("tinggi acak min/max: %d / %d" %
          (min(r["height"] for r in random_results), max(r["height"] for r in random_results)))
    print("total node dikunjungi saat %d insert: terurut=%d, acak=%.0f" %
          (n, sorted_result["total_insert"], avg("total_insert")))
    print()



def experiment_2(n=100000, max_size=1000000, queries=50):
    rnd = random.Random(42)
    sizes = [rnd.randint(0, max_size) for _ in range(n)]
    widths = [1000, 10000, 100000]
    starts = [[rnd.randint(0, max_size - w) for _ in range(queries)] for w in widths]

    print("=== Eksperimen 2: B-tree, n = %d file, size acak 0..%d ===" % (n, max_size))
    print("Rata-rata node dikunjungi per query (%d query per lebar rentang)" % queries)
    header = "%-6s | %-6s | %-9s |" % ("Order", "Tinggi", "Total node")
    for w in widths:
        header += " lebar %-7d (hasil~%-5d) |" % (w, n * w // max_size)
    print(header)

    for order in [3, 16, 128]:
        tree = BTree(order)
        for node_id in range(n):
            tree.insert(sizes[node_id], node_id)
        row = "%-6d | %-6d | %-9d |" % (order, tree.height(), tree.node_count())
        for wi in range(len(widths)):
            total_visited = 0
            total_hits = 0
            for low in starts[wi]:
                hits = tree.range_search(low, low + widths[wi])
                total_visited += tree.last_visited
                total_hits += len(hits)
            row += " %-13.1f (hasil %-7.0f) |" % (total_visited / queries, total_hits / queries)
        print(row)
    print("Referensi log_m(n): m=3 -> %.1f, m=16 -> %.1f, m=128 -> %.1f" %
          (math.log(n, 3), math.log(n, 16), math.log(n, 128)))
    print()


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("1", "all"):
        experiment_1()
    if which in ("2", "all"):
        experiment_2()
