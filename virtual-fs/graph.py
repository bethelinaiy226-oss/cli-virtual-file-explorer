CONTAIN = "contain"
LINK = "link"


class DirectedGraph:
    def __init__(self):
        self._out = []        # _out[v] = list of (tujuan, jenis)
        self._in = []         # _in[v]  = list of (asal, jenis)
        self._alive = []
        self._vertex_count = 0

    # ---------- vertex ----------
    def add_vertex(self, v):
        while len(self._alive) <= v:
            self._out.append([])
            self._in.append([])
            self._alive.append(False)
        if not self._alive[v]:
            self._alive[v] = True
            self._vertex_count += 1

    def has_vertex(self, v):
        return 0 <= v < len(self._alive) and self._alive[v]

    def vertex_count(self):
        return self._vertex_count

    def remove_vertex(self, v):
        """Hapus vertex beserta semua edge masuk dan keluarnya."""
        if not self.has_vertex(v):
            return False
        for target, kind in list(self._out[v]):
            self.remove_edge(v, target, kind)
        for source, kind in list(self._in[v]):
            self.remove_edge(source, v, kind)
        self._alive[v] = False
        self._vertex_count -= 1
        return True

    # ---------- edge ----------
    def add_edge(self, u, v, kind):
        if not (self.has_vertex(u) and self.has_vertex(v)):
            raise ValueError("vertex tidak ada")
        if self.has_edge(u, v, kind):
            return False
        self._out[u].append((v, kind))
        self._in[v].append((u, kind))
        return True

    def has_edge(self, u, v, kind):
        return self.has_vertex(u) and (v, kind) in self._out[u]

    def remove_edge(self, u, v, kind):
        if not self.has_edge(u, v, kind):
            return False
        self._out[u].remove((v, kind))
        self._in[v].remove((u, kind))
        return True

    def out_neighbors(self, u, kind):
        if not self.has_vertex(u):
            return []
        return [v for v, k in self._out[u] if k == kind]

    def in_neighbors(self, v, kind):
        if not self.has_vertex(v):
            return []
        return [u for u, k in self._in[v] if k == kind]

    def link_target(self, u):
        """ID target symlink u, atau None jika link putus."""
        targets = self.out_neighbors(u, LINK)
        return targets[0] if targets else None

    def edge_count(self, kind):
        total = 0
        for edges in self._out:
            for _, k in edges:
                if k == kind:
                    total += 1
        return total
