# Nested Loops — Pairs, Triplets, Combinations vs Permutations

## Why `j` starts at `i + 1`

Example: `nums = [a, b, c]` (indices 0, 1, 2)

**If `j` started at 0:**
```
i=0:  (0,0) (0,1) (0,2)
i=1:  (1,0) (1,1) (1,2)
i=2:  (2,0) (2,1) (2,2)
```
- `(0,0)`, `(1,1)`, `(2,2)` → same element used twice ❌
- `(1,0)` = `(0,1)` reversed → already checked when `i = 0` ❌

**With `j` from `i + 1`:**
```
i=0:  (0,1) (0,2)
i=1:  (1,2)
i=2:  (nothing)
```
Each pair once, no self-pairs ✅

**Argument:** any pair `p < q` is checked when `i = p` (then `j` runs over everything after `p`, including `q`). By the time `i` reaches `q`, the pair is done, so looking backwards only repeats it.

Grid view — only cells **above the diagonal** matter:
```
        j=0   j=1   j=2
i=0      ✗    (0,1) (0,2)
i=1      ✗     ✗    (1,2)
i=2      ✗     ✗     ✗
   diagonal = self-pair, below = repeat
```

## Extending to `i, j, k` (3Sum brute force)

```python
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            ...
```

**Claim:** every set of 3 different indices is checked **exactly once**, in order `i < j < k`.

Name any 3 different indices so that `p < q < s`:
- **Checked:** `i = p` → `j` reaches `q` → `k` reaches `s` ✅
- **Only once:** the same 3 indices have 3! = 6 orders:
  `(p,q,s) (p,s,q) (q,p,s) (q,s,p) (s,p,q) (s,q,p)`
  The loops only allow `i < j < k`, so only `(p,q,s)` qualifies. The other 5 would need looking backwards ✅
- **No reuse:** `j ≥ i + 1`, `k ≥ j + 1` → all three are different ✅

Example `[a, b, c, d]`:
```
(0,1,2) (0,1,3) (0,2,3) (1,2,3)   → 4 triplets = C(4, 3)
```

**General rule:** nested loops that each start right after the previous index pick each group exactly once.
C(n, 2) pairs, C(n, 3) triplets → C(n, 3) ≈ n³/6 → **O(n³)**

## Combinations vs Permutations

**Permutations (all orderings)** — every loop from 0, skip used indices:
```python
for i in range(n):
    for j in range(n):
        if j == i:
            continue
        for k in range(n):
            if k == i or k == j:
                continue
            # (i, j, k) — every ORDERING of 3 different indices
```

| | Combinations | Permutations |
|---|---|---|
| Order matters? | No — `{0,1,2}` once | Yes — all 6 orders |
| Loops | `j` from `i+1`, `k` from `j+1` | All from 0, skip used |
| Count (3 of n) | n(n−1)(n−2) / 6 | n(n−1)(n−2) |
| Used in | 3Sum, 4Sum (a triplet is a set) | Order-matters problems |

Ratio = 3! = 6.

Built-ins: `itertools.combinations(range(n), 3)`, `itertools.permutations(range(n), 3)`
Any length (not fixed 3) → **backtracking** (LC 46 Permutations, LC 78 Subsets).

## Index duplicates ≠ value duplicates

`i < j < k` removes **index** duplicates only.
3Sum `[-1, 0, 1, 2, -1, -4]`: indices `(0,1,2)` and `(1,2,4)` are different, but both are `{-1, 0, 1}` by value (−1 appears twice).

Brute-force fix: sort each triplet, then dedupe with a set of tuples.
```python
for t in ans:
    t.sort()
seen, res = set(), []
for t in ans:
    if tuple(t) not in seen:
        seen.add(tuple(t))
        res.append(t)
```
Still O(n³) → TLE for n = 3000. Optimal: sort `nums`, fix `i`, run Two Sum II on the right part (O(n²)), skip equal neighbours for value duplicates.