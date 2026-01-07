from fastalgo.ds.union_find import UnionFind

def test_find_returns_self_for_new_item():
    uf = UnionFind()
    assert uf.find(10) == 10