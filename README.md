# Central Binomial Identity Search Engine

Can six different positive integers give two equal products of central binomial coefficients? Write $B(n)=\binom{2n}{n}$. This Python program finds identities of the form

$$B(i)B(j)B(k)=B(r)B(s)B(t).$$

Use it to check a proposed family against every match in a finite range, find examples for a proof, or compare prime-exponent filtering with direct multiplication.

## Run it

Python 3.9+ with the standard library. From the repository root, including in Termux, run

```sh
python3 Engine.py
python3 Engine.py --limit 50
python3 Engine.py --shifted --limit 500
```

The limit is the largest allowed index on either side. Each triple is sorted and swapping sides does not create a new match. The default exhaustive search examines all 1,313,400 increasing triples through 200. It stores one entry per triple, so memory grows roughly cubically. Start with 50 on a memory-limited device.

## All five matches through 200

| Left indices | Right indices | Classification |
| --- | --- | --- |
| (2, 6, 49) | (3, 4, 50) | generator |
| (3, 8, 97) | (4, 6, 98) | generator |
| (4, 10, 161) | (5, 8, 162) | generator |
| (17, 33, 175) | (18, 31, 176) | other |
| (19, 33, 87) | (20, 31, 88) | other |

The generator uses $(a,2a+2,c)$ and $(a+1,2a,c+1)$ with $a\ge2$ and $c=8a^2+8a+1$. The label **other** replaces the old “sporadic” label. It only indicates that the pair falls outside this formula. The default output now includes both groups.

## How to check completeness

[Engine.py](Engine.py) groups triples by the summed exponents of 16 primes in their products. Each prime power contributes at most one to the exponent of a central binomial coefficient by Legendre's formula. This bounds each summed exponent by three times the floor of the base-two logarithm of twice the limit. The program allocates enough bits per field to prevent carries.

Equal products must enter the same bucket. Within a bucket every disjoint pair is compared by exact integer multiplication, so a filter collision cannot produce a false match.

[The independent check](crosscheck.py) groups triples directly by their full integer products. It compares the complete set of pairs at 200 with the engine's results. Run it separately from the tests.

```sh
python3 -m unittest -v
python3 crosscheck.py
```

## A faster experiment for one pattern

All five pairs above have the form $(a,b,c)$ and $(a+1,b-2,c+1)$. The adjacent ratio is

$$R(n)=\frac{B(n+1)}{B(n)}=4-\frac{2}{n+1}.$$

Cancelling the products gives $R(a)R(c)=R(b-2)R(b-1)$. Solve for the last index directly.

$$c=\frac{2}{4-R(b-2)R(b-1)/R(a)}-1.$$

The `--shifted` mode scans pairs with $b\ge a+4$, keeps integral solutions with $b<c<N$, and checks each product exactly. This takes a quadratic number of candidate pairs and avoids storing triple buckets.

Through 500 the pattern search returns six generator cases and three others. The additional example first fits at 390.

$$B(87)B(144)B(389)=B(88)B(142)B(390).$$

This is a restricted search above 200. It does not establish that every identity follows this pattern or that any example is new.

[Jason Northrup's engineering portfolio](https://github.com/jason21680-ui/Engineering-Tech-)
