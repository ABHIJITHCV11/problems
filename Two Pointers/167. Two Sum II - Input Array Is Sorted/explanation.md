# 167. Two Sum II - Input Array Is Sorted — Proof

## Solution

```python
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l, r = 0, len(numbers) - 1
        while l < r:
            s = numbers[l] + numbers[r]
            if s == target:
                return [l + 1, r + 1]
            elif s > target:
                r -= 1
            else:
                l += 1
        return []
```

## Notation

- `(i, j)` → the answer pair (two indices), `numbers[i] + numbers[j] == target`
- `[l, r]` → the current window, all indices from `l` to `r` inclusive

## Invariant

> The answer pair `(i, j)` always lies inside `[l, r]`, i.e. `l ≤ i < j ≤ r`.
> Everything outside the window has been **proven** not to be the answer.

## Initialization

`l = 0`, `r = n - 1` → the window is the whole array, so the answer is inside it. Nothing excluded yet.

## Maintenance

### Case 1: `numbers[l] + numbers[r] > target` → throw away `r`

Any other partner of `r` is some `l'` with `l + 1 ≤ l' ≤ r - 1`.
Array is sorted and `l' ≥ l` → `numbers[l'] ≥ numbers[l]`, so:

    numbers[l'] + numbers[r]  ≥  numbers[l] + numbers[r]  >  target

→ `r` is too big with **every** surviving partner → `r` is dead → `j ≠ r`.

Why not throw away `l`? **No proof `l` is dead.** `l` was too big only with `numbers[r]`, the largest value left. With a smaller partner it may still hit the target.
e.g. `[2, 7, 11, 15]`, target 13: at `(0, 3)`, 2 + 15 = 17 > 13, but 2 + 11 = 13 is the answer.

→ Answer still in `[l, r - 1]` → invariant holds after `r -= 1`.

### Case 2: `numbers[l] + numbers[r] < target` → throw away `l`

Any other partner of `l` is some `r'` with `l + 1 ≤ r' ≤ r - 1`.
Array is sorted and `r' ≤ r` → `numbers[r'] ≤ numbers[r]`, so:

    numbers[l] + numbers[r']  ≤  numbers[l] + numbers[r]  <  target

→ `l` is too small with **every** surviving partner → `l` is dead → `i ≠ l`.

Why not throw away `r`? **No proof `r` is dead.** `r` was too small only with `numbers[l]`, the smallest value left. With a bigger partner it may still hit the target.

→ Answer still in `[l + 1, r]` → invariant holds after `l += 1`.

### Case 3: `numbers[l] + numbers[r] == target` → return `[l + 1, r + 1]` (1-indexed)

## Termination

- Every iteration shrinks `r - l` by exactly 1 → at most `n - 1` iterations → the loop ends.
- The answer can never leave the window (we only throw away proven-dead ends), and the window keeps shrinking → we must land on `(i, j)` before `l` and `r` cross.
- If no answer were guaranteed, reaching `l == r` would **prove** no pair exists.

## Why start at the two ends

`numbers[l]` = smallest value left, `numbers[r]` = largest value left.
- Too big → `r` fails even with the smallest partner → `r` dead
- Too small → `l` fails even with the largest partner → `l` dead

Starting both on the left (`l = 0, r = 1`): too small → both moves increase the sum → no way to tell which end is dead → no elimination → O(n²).

## Complexity

- **Time: O(n)** — `r - l` starts at `n - 1` and drops by exactly 1 per iteration, O(1) work each → at most `n - 1` iterations.
- **Space: O(1)** — only `l`, `r`, `s`, and a 2-element result.

## Pattern: eliminate with proof

Sorted input + pair search → pointers at the extremes → each comparison **proves** one end can't be in the answer → throw it away.
Key sentence: *"every step throws away one end, and I can prove it was never part of the answer."*
Reused in: 3Sum, 4Sum, Container With Most Water, Boats to Save People.