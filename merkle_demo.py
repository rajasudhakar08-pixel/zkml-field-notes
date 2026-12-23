"""Toy Merkle commitment over a list of integers (field elements).

Used to understand how a prover commits to a vector of values and later opens
one entry without revealing the rest. Not constant-size and not a polynomial
commitment, just the simplest version of the idea.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass

from field_playground import P


def _hash(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(left + right).digest()


def _leaf(value: int) -> bytes:
    return hashlib.sha256(f"leaf:{value % P}".encode()).digest()


@dataclass(frozen=True)
class MerkleProof:
    index: int
    siblings: list[bytes]


class MerkleTree:
    def __init__(self, values: list[int]) -> None:
        if not values:
            raise ValueError("tree needs at least one leaf")
        self.size = len(values)
        self.levels: list[list[bytes]] = [[_leaf(v) for v in values]]
        while len(self.levels[-1]) > 1:
            level = self.levels[-1]
            padded = level + ([b"\x00" * 32] if len(level) % 2 else [])
            self.levels.append(
                [_hash(padded[i], padded[i + 1]) for i in range(0, len(padded), 2)]
            )

    @property
    def root(self) -> bytes:
        return self.levels[-1][0]

    def proof(self, index: int) -> MerkleProof:
        if not 0 <= index < self.size:
            raise IndexError("leaf index out of range")
        siblings: list[bytes] = []
        pos = index
        for level in self.levels[:-1]:
            sibling = pos ^ 1
            siblings.append(level[sibling] if sibling < len(level) else b"\x00" * 32)
            pos //= 2
        return MerkleProof(index=index, siblings=siblings)

    @staticmethod
    def verify(root: bytes, value: int, proof: MerkleProof, size: int) -> bool:
        acc = _leaf(value)
        pos = proof.index
        for sibling in proof.siblings:
            acc = _hash(acc, sibling) if pos % 2 == 0 else _hash(sibling, acc)
            pos //= 2
        # A real verifier also checks the tree size / proof length to rule out
        # second-preimage tricks on odd-sized trees.
        expected_len = (size - 1).bit_length()
        return len(proof.siblings) == expected_len and acc == root


if __name__ == "__main__":
    weights = [3, 1, 4, 1, 5, 9, 2]
    tree = MerkleTree(weights)
    print("root:", tree.root.hex()[:32], "...")
    p = tree.proof(4)
    print("opening weights[4] =", weights[4], "valid:", MerkleTree.verify(tree.root, weights[4], p, tree.size))
    print("tampered value valid:", MerkleTree.verify(tree.root, weights[4] + 1, p, tree.size))
