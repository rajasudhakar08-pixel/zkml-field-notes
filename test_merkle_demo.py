import pytest

from merkle_demo import MerkleTree


@pytest.mark.parametrize("size", [1, 2, 3, 5, 7, 8, 13])
def test_every_leaf_opens(size):
    values = list(range(100, 100 + size))
    tree = MerkleTree(values)
    for i, v in enumerate(values):
        assert MerkleTree.verify(tree.root, v, tree.proof(i), size)


def test_tampered_value_fails():
    values = [3, 1, 4, 1, 5]
    tree = MerkleTree(values)
    assert not MerkleTree.verify(tree.root, 6, tree.proof(4), len(values))


def test_root_changes_when_leaf_changes():
    assert MerkleTree([1, 2, 3]).root != MerkleTree([1, 2, 4]).root


def test_empty_tree_and_bad_index():
    with pytest.raises(ValueError):
        MerkleTree([])
    with pytest.raises(IndexError):
        MerkleTree([1, 2]).proof(2)
