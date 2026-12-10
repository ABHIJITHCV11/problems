## Proof — Part 1: nothing is missed

**Inner loop = Two Sum II.**
For one fixed `i`, the two pointers search `nums[i+1 .. n-1]` for pairs summing to `-nums[i]`.
Same elimination proof as Two Sum II → every such pair is found.

**Skipping a duplicate `i` is safe.**
Sorted `[-4, -1, -1, 0, 1, 2]`:

```
i = 1 (value -1) → searches indices 2..5 → [-1, 0, 1, 2]   finds [-1,-1,2], [-1,0,1]
i = 2 (value -1) → searches indices 3..5 → [0, 1, 2]       would find [-1,0,1] again
```

Indices 3..5 are inside 2..5, and the first value is the same (−1).
→ Everything `i = 2` could find, `i = 1` already found → skip `i = 2`, nothing lost.
General: if `nums[i] == nums[i-1]`, the previous `i` searched a bigger range with the same first value.

**Skipping a duplicate `l` is safe.**
For a fixed `i` and an `l` value, the `r` value is forced: `nums[r] = -(nums[i] + nums[l])`.
Same `l` value again → same `r` value → same triplet → nothing new lost.

**`break` when `nums[i] > 0` is safe.**
Sorted → `nums[l]`, `nums[r]` ≥ `nums[i]` > 0 → sum > 0 → no more triplets possible.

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


## kona kona

so we are doing sort()
skipping thing and 2 sum 2

we did skipping thing to avoiud udplicates|
part 2

then we say
part 1 is also satisfiled ? (nothing is missed even tho we skipped )
sio thati t ?

Yes, that's it. The order of reasoning is:

- Sort + Two Sum II alone finds every valid triplet, but some appear more than once (like your brute force did).
- Add the skips to remove the repeats → Part 2 ✅
- Check that the skips didn't throw away anything new: each skipped case would only have rebuilt a triplet already found → Part 1 still holds ✅