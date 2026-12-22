"""Exact central binomial product identities on six distinct indices."""
import argparse
from fractions import Fraction
from itertools import combinations
from math import comb, prod

ANCHORS = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 137)


def vp_C(n, p):
    """Exponent of prime p in C(2n,n), by Legendre's formula."""
    if p < 2:
        raise ValueError("p must be a prime")
    exponent = 0
    power = p
    while power <= 2*n:
        exponent += (2*n)//power - 2*(n//power)
        power *= p
    return exponent


def generator_keys_upto(N):
    keys = set()
    a = 2
    while True:
        c = 8*a*a + 8*a + 1
        if c + 1 > N:
            return keys
        keys.add(frozenset((frozenset((a, 2*a+2, c)),
                            frozenset((a+1, 2*a, c+1)))))
        a += 1


def _candidates(limit):
    # Each exponent is at most floor(log2(2N)). Reserve enough bits
    # for THREE exponents per field so addition cannot carry across fields.
    width = (3*((2*limit).bit_length()-1)).bit_length()
    keys = [sum(vp_C(n, p) << (i*width) for i, p in enumerate(ANCHORS))
            for n in range(limit+1)]
    buckets = {}
    for triple in combinations(range(1, limit+1), 3):
        i, j, k = triple
        key = keys[i] + keys[j] + keys[k]
        previous = buckets.get(key)
        if previous is None:
            buckets[key] = triple
            continue
        if isinstance(previous, tuple):
            previous = [previous]
            buckets[key] = previous
        for other in previous:
            if i not in other and j not in other and k not in other:
                yield other, triple
        previous.append(triple)


def _shifted(limit):
    # B(n+1)/B(n) = 4 - 2/(n+1). Solve for the last index exactly.
    def ratio(n):
        return Fraction(4*n+2, n+1)

    for a in range(1, limit):
        for b in range(a+4, limit):
            gap = 4 - ratio(b-2)*ratio(b-1)/ratio(a)
            if gap <= 0:
                continue
            c = 2/gap - 1
            if c.denominator == 1 and b < c < limit:
                yield (a, b, int(c)), (a+1, b-2, int(c)+1)


def search(limit=200, *, shifted=False):
    """Return sorted (left, right, label) matches, including generator cases."""
    if limit < 1:
        raise ValueError("limit must be positive")
    if limit < 6:
        return []
    family = generator_keys_upto(limit)
    values = [comb(2*n, n) for n in range(limit+1)]
    results = []
    candidates = _shifted if shifted else _candidates
    for left, right in candidates(limit):
        if prod(values[i] for i in left) != prod(values[i] for i in right):
            continue
        key = frozenset((frozenset(left), frozenset(right)))
        label = "generator" if key in family else "other"
        results.append((left, right, label))
    return sorted(results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-n", "--limit", type=int, default=200,
                        help="largest index, inclusive (default 200)")
    parser.add_argument("--shifted", action="store_true",
                        help="only test the (+1,-2,+1) pattern, not all triples")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("limit must be positive")
    mode = "shifted pattern only" if args.shifted else "exhaustive"
    print(f"N={args.limit} ({mode})")
    results = search(args.limit, shifted=args.shifted)
    for left, right, label in results:
        print(f"{label:9} {left} = {right}")
    known = sum(label == "generator" for _, _, label in results)
    print(f"Total: {len(results)} | generator: {known} | other: {len(results)-known}")


if __name__ == "__main__":
    main()
