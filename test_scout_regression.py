from pyqtree import Index


def test_iteration_includes_the_root_before_and_after_splitting():
    index = Index((0, 0, 10, 10), max_items=1)
    index.insert('first', (1, 1, 2, 2))
    assert list(index) == [index]
    index.insert('second', (7, 7, 8, 8))
    quads = list(index)
    assert quads[0] is index
    assert quads[1:] == index.children


if __name__ == '__main__':
    test_iteration_includes_the_root_before_and_after_splitting()
