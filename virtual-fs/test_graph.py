import os
import sys

_CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
_ROOT_DIR = os.path.dirname(_CURRENT_DIR)
for _path in (_CURRENT_DIR, _ROOT_DIR):
    if _path not in sys.path:
        sys.path.insert(0, _path)

from graph import DirectedGraph, CONTAIN, LINK


def make():
    g = DirectedGraph()
    for v in range(4):
        g.add_vertex(v)
    return g


def traverse_with_cycle_detection(graph, start, kind=None):
    """DFS sederhana dengan path aktif (ancestors) agar cycle tidak loop."""
    visited_order = []
    cycles = []

    def dfs(u, active_path):
        visited_order.append(u)
        active_path.add(u)
        if kind is None:
            neighbors = [v for v, _ in graph._out[u]]
        else:
            neighbors = graph.out_neighbors(u, kind)
        for v in neighbors:
            if v in active_path:
                cycles.append((u, v))
            else:
                dfs(v, active_path)
        active_path.remove(u)

    dfs(start, set())
    return visited_order, cycles


def test_vertices_and_edges():
    g = make()
    assert g.vertex_count() == 4
    assert g.add_edge(0, 1, CONTAIN) is True
    assert g.add_edge(0, 1, CONTAIN) is False       # duplikat
    assert g.has_edge(0, 1, CONTAIN)
    assert not g.has_edge(1, 0, CONTAIN)             # berarah
    assert g.out_neighbors(0, CONTAIN) == [1]
    assert g.in_neighbors(1, CONTAIN) == [0]


def test_edge_kinds_are_separate():
    g = make()
    g.add_edge(0, 1, CONTAIN)
    g.add_edge(2, 1, LINK)
    assert g.out_neighbors(0, LINK) == []
    assert g.link_target(2) == 1
    assert g.link_target(0) is None


def test_remove_edge():
    g = make()
    g.add_edge(0, 1, CONTAIN)
    assert g.remove_edge(0, 1, CONTAIN) is True
    assert g.remove_edge(0, 1, CONTAIN) is False
    assert g.in_neighbors(1, CONTAIN) == []


def test_remove_vertex_removes_incident_edges():
    g = make()
    g.add_edge(0, 1, CONTAIN)
    g.add_edge(1, 2, CONTAIN)
    g.add_edge(3, 1, LINK)
    assert g.remove_vertex(1) is True
    assert g.vertex_count() == 3
    assert g.out_neighbors(0, CONTAIN) == []
    assert g.link_target(3) is None          # link jadi putus
    assert g.in_neighbors(2, CONTAIN) == []
    assert g.remove_vertex(1) is False


def test_edge_to_missing_vertex_raises():
    g = make()
    try:
        g.add_edge(0, 99, CONTAIN)
        assert False
    except ValueError:
        pass


def test_cycle_edges_allowed_and_traversal_terminates():
    g = make()
    g.add_edge(0, 1, CONTAIN)
    g.add_edge(1, 0, LINK)                   # cycle bolak-balik: 0 -> 1 -> 0
    assert g.edge_count(CONTAIN) == 1
    assert g.edge_count(LINK) == 1

    order, cycles = traverse_with_cycle_detection(g, 0)
    assert order == [0, 1]
    assert (1, 0) in cycles


def test_self_loop_link_and_shared_target_not_cycle():
    g = make()
    g.add_edge(0, 1, CONTAIN)
    g.add_edge(0, 2, CONTAIN)
    g.add_edge(1, 1, LINK)                   # symlink ke dirinya sendiri
    g.add_edge(1, 3, LINK)                   # link ke target 3
    g.add_edge(2, 3, LINK)                   # link kedua ke target yang sama (3)

    assert g.link_target(1) == 1
    assert g.link_target(2) == 3
    assert g.in_neighbors(3, LINK) == [1, 2]

    # Dari 1 ke 3 lalu dari 2 ke 3 bukan cycle karena lewat cabang berbeda
    _, cycles_from_3 = traverse_with_cycle_detection(g, 3, LINK)
    assert cycles_from_3 == []

    # Self-loop pada 1 terdeteksi sebagai cycle (1, 1) dan tidak loop tak berhingga
    _, cycles_from_1 = traverse_with_cycle_detection(g, 1, LINK)
    assert (1, 1) in cycles_from_1


def test_broken_link_after_target_removed_and_recreated():
    g = make()
    g.add_edge(0, 1, CONTAIN)
    g.add_edge(2, 1, LINK)
    assert g.link_target(2) == 1

    # Hapus target (1) -> symlink 2 menjadi broken
    assert g.remove_vertex(1) is True
    assert g.link_target(2) is None

    # Buat vertex baru dengan ID berbeda (misalnya 4) -> link lama tetap broken
    g.add_vertex(4)
    assert g.link_target(2) is None
    assert not g.has_edge(2, 4, LINK)


if __name__ == "__main__":
    try:
        import run_tests
        run_tests.run_module("test_graph")
    except (ImportError, AttributeError):
        for name, fn in sorted(globals().items()):
            if name.startswith("test_") and callable(fn):
                fn()
        print("Semua tes Graph lulus")
