## Proof — Part 1: nothing is missed

- **Inner loop = Two Sum II.** For a fixed `i`, the elimination invariant holds: each move throws away an end that can't pair with any survivor (sorted → `≤` chain). So every pair in `[i+1, n-1]` summing to `-nums[i]` is found.
- **Skipping duplicate `i` is safe.** If `nums[i] == nums[i-1]`, round `i-1` searched `[i, n-1]`, which includes `[i+1, n-1]`. Every triplet round `i` could find was already found.
- **Skipping duplicate `l` is safe.** For fixed `i` and a fixed `l` value, the `r` value is forced: `r = -(nums[i] + nums[l])`. Same `l` value → same triplet → nothing new lost.
- **`break` when `nums[i] > 0` is safe.** Sorted → all three values > 0 → sum > 0.

## Proof — Part 2: nothing is repeated

- **First slot (`i`):** each distinct value is used as the first slot only once (its first copy). Sorted → equal values are neighbours → comparing with `nums[i-1]` is enough.
- **Second slot (`l`):** after a match, jump `l` past equal values, so the same `(i, l)` value pair is never used twice.
- **Third slot (`r`):** forced by `i` and `l` → no separate dedup needed.
- **After a match, move both:** the current `l` value pairs only with this `r` value and vice versa → both used up.
- **Why skip only `l`, not `r`:** new `l` value is bigger → with the same old `r` value, `s > 0` → the normal `r -= 1` moves `r` past its duplicates.

## Traps

- ❌ `if nums[i] == nums[i + 1]: continue` — skips the **first** copy, which is the only one that can use the second copy as a partner.
  `[-1, -1, 2]` → loses `[-1, -1, 2]`. Always compare with `i - 1`.
- ❌ Forgetting `l < r` in the skip loop → index out of range.
- ❌ After a match, moving only one pointer → infinite loop or a repeated triplet.

## Complexity

- **Time:** sort O(n log n) + n rounds × O(n) Two Sum II = **O(n²)** (dominates).
- **Space:** O(1) extra besides the output (Timsort can use up to O(n) — mention if asked).

## Template (kSum)

| Problem | Fixed loops | Then | Time |
|---|---|---|---|
| Two Sum II | 0 | two pointers | O(n) |
| 3Sum | 1 (`i`) | two pointers | O(n²) |
| 4Sum | 2 (`i`, `j`) | two pointers | O(n³) |

3 steps + 2 skips: **sort → fix → Two Sum II**, skip duplicate fixed value, skip duplicate `l` after a match.