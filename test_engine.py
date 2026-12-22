import unittest
from math import comb, prod
from unittest.mock import patch

import Engine
from crosscheck import direct


class IdentityTests(unittest.TestCase):
    def test_small_limits(self):
        with self.assertRaises(ValueError):
            Engine.search(0)
        for n in (1, 5, 6, 25, 49, 50, 68, 69, 87, 88, 98):
            self.assertEqual([(l, r) for l, r, _ in Engine.search(n)], sorted(direct(n)))

    def test_filter_collisions(self):
        # A deliberately weak filter forces large buckets of unequal products.
        with patch.object(Engine, "ANCHORS", (2,)):
            self.assertEqual(Engine.search(12), [])

    def test_default(self):
        expected = [
            ((2, 6, 49), (3, 4, 50), "generator"),
            ((3, 8, 97), (4, 6, 98), "generator"),
            ((4, 10, 161), (5, 8, 162), "generator"),
            ((17, 33, 175), (18, 31, 176), "other"),
            ((19, 33, 87), (20, 31, 88), "other"),
        ]
        self.assertEqual(Engine.search(), expected)
        self.assertEqual(Engine.search(200, shifted=True), expected)

    def test_shifted_boundary(self):
        match = ((87, 144, 389), (88, 142, 390), "other")
        self.assertNotIn(match, Engine.search(389, shifted=True))
        self.assertIn(match, Engine.search(390, shifted=True))
        left, right, _ = match
        self.assertEqual(prod(comb(2*i, i) for i in left),
                         prod(comb(2*i, i) for i in right))

    def test_valuations(self):
        for n in range(1, 201):
            for p in Engine.ANCHORS:
                x = comb(2*n, n)
                e = 0
                while x % p == 0:
                    x //= p
                    e += 1
                self.assertEqual(Engine.vp_C(n, p), e)


if __name__ == "__main__":
    unittest.main()
