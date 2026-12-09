# 881. Boats to Save People — Full Correctness Proof

## Setup
- `people` is sorted. `l` = lightest person still on the shore, `r` = heaviest person still on the shore.
- A boat holds at most 2 people, with total weight ≤ `limit`.
- Everyone weighs ≤ `limit`, so anyone can always ride alone.
- **OPT** = any arrangement that uses the minimum possible number of boats. Several may exist. We don't know which one, we only know at least one exists.

## What we need to show
1. At every step, greedy's move is **safe**: there's an optimal arrangement for the people on the shore that agrees with that move.
2. If every move is safe, greedy ends with the minimum number of boats.

---

## Branch 1: `p[l] + p[r] > limit` → greedy sends `r` alone

**Proof (elimination):**

Any other partner of `r` is some `l'` with `l ≤ l' < r`. The array is sorted, so `p[l'] ≥ p[l]`. Then:

    p[l'] + p[r]  ≥  p[l] + p[r]  >  limit

So `r` can't share a boat with anyone left. In every valid arrangement, `r` rides alone, OPT included. Greedy does the same thing, so it's safe. ✅

---

## Branch 2: `p[l] + p[r] ≤ limit` → greedy pairs `[r, l]`

Here `r` has options: it could ride with `l`, with someone else, or alone. Greedy picks `l`, so we need to show this choice doesn't cost us.

**Proof (exchange argument):**

Take any OPT. We'll reshape it to contain `[r, l]` without adding boats. Look at where `r` and `l` are in OPT:

### Case A: `[r, l]` already together
OPT already agrees with greedy. ✅

### Case B: `r` with `x`, `l` with `y`

    OPT:      [r, x]   [l, y]
    Swapped:  [r, l]   [x, y]

- `[r, l]` fits: we're in Branch 2, so `p[r] + p[l] ≤ limit`. ✅
- `[x, y]` fits:
  - `r` is the heaviest, so `p[y] ≤ p[r]`
  - `r` and `x` shared a boat, so `p[x] + p[r] ≤ limit`
  - Therefore `p[x] + p[y] ≤ p[x] + p[r] ≤ limit` ✅

Still 2 boats. ✅

### Case C: `r` alone, `l` with `y`

    OPT:      [r]      [l, y]
    Swapped:  [r, l]   [y]

- `[r, l]` fits (Branch 2). ✅
- `[y]` alone always fits. ✅

Still 2 boats. ✅

### Case D: `r` with `x`, `l` alone

    OPT:      [r, x]   [l]
    Swapped:  [r, l]   [x]

- `[r, l]` fits (Branch 2). ✅
- `[x]` alone always fits. ✅

Still 2 boats. ✅

### Case E: `r` alone, `l` alone

    OPT:      [r]   [l]
    Swapped:  [r, l]

That's 1 boat instead of 2, which would beat OPT. That's impossible, since OPT is already the minimum, so this case can't happen. ✅

### Result for Branch 2
In every possible case, OPT can be rearranged to contain `[r, l]` with no more boats. The rearranged version is therefore also optimal and agrees with greedy. Pairing `[r, l]` is safe. ✅

---

## Putting the steps together (induction)
- After each step, the people left are `[l, r]` with one or both ends removed. That's a smaller version of the same problem.
- Each step is safe, so greedy has used the minimum number of boats for everyone sent so far, and an optimal arrangement for everyone left still exists.
- The loop ends when nobody's left (`l > r`). Every step was safe, so the total boats is the minimum. ∎
