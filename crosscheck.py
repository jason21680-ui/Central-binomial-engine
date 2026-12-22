"""Independent exhaustive check using direct products, no prime sieve."""
from itertools import combinations
from math import comb


def direct(limit):
    values = [comb(2*i, i) for i in range(limit+1)]
    groups = {}
    matches = set()
    for i, j, k in combinations(range(1, limit+1), 3):
        value = values[i]*values[j]*values[k]
        triple = (i, j, k)
        previous = groups.get(value)
        if previous is None:
            groups[value] = triple
            continue
        if isinstance(previous, tuple):
            previous = [previous]
            groups[value] = previous
        for other in previous:
            if set(other).isdisjoint(triple):
                matches.add((other, triple))
        previous.append(triple)
    return matches


if __name__ == "__main__":
    from Engine import search
    expected = direct(200)
    found = {(left, right) for left, right, _ in search(200)}
    if found != expected:
        raise SystemExit(f"Disagreement: {found ^ expected}")
    print(f"Both searches agree on all {len(found)} matches at N=200.")
