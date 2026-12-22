# Central Binomial Identity Search Engine

When do two disjoint triples of indices give exactly the same product of central binomial coefficients?

Write $B(n)=\binom{2n}{n}$. [Engine.py](Engine.py) searches for

$$B(i)B(j)B(k)=B(r)B(s)B(t)$$

with six distinct indices from 1 through 200. Order within each triple and the order of the two sides do not matter.

## Results at N = 200

The current program reports **two matches** after excluding its built-in generator family. Both equalities also pass direct integer multiplication.

| Left indices | Right indices |
| --- | --- |
| (17, 33, 175) | (18, 31, 176) |
| (19, 33, 87) | (20, 31, 88) |

The output label `SPORADIC` means the match falls outside the family encoded in `generator_keys_upto`. Either match could belong to another family. This finite search makes no claim of novelty or completeness beyond 200.

## Reproduce the search

From the repository root, run `python3 Engine.py`. Only the Python standard library is required. The final line should read `DONE. Sporadic nodes: 2`.

To check both identities independently, run this Python snippet.

```python
from math import comb, prod

def product(indices):
    return prod(comb(2*n, n) for n in indices)

for left, right in [
    ((17, 33, 175), (18, 31, 176)),
    ((19, 33, 87), (20, 31, 88)),
]:
    print(left, right, product(left) == product(right))
```

## How the search works

1. Group all 1,313,400 triples by the exponents of 16 selected primes in their products. Equal products must land in the same group.
2. Skip pairs with shared indices and the built-in family below.
3. Compare exponents for every prime through 400. All prime factors of the coefficients lie in this range, so agreement proves equality.

For $c=8a^2+8a+1$, the excluded triples are $(a,2a+2,c)$ and $(a+1,2a,c+1)$. The cases $a=2,3,4$ fit the search range.

[Engineering projects by Jason Northrup](https://github.com/jason21680-ui/Engineering-Tech-)
