import importlib
import sys

MODULES = ["test_hash", "test_bst", "test_btree", "test_graph",
           "test_filesystem", "test_commands"]


def run_module(name):
    module = importlib.import_module(name)
    count = 0
    for attr in dir(module):
        if attr.startswith("test_"):
            getattr(module, attr)()
            print("PASS", name + "." + attr)
            count += 1
    return count


if __name__ == "__main__":
    total = 0
    for mod in MODULES:
        total += run_module(mod)
    print("Semua %d tes lulus" % total)
    sys.exit(0)
