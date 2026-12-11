# 42. Trapping Rain Water — Notes

## Problem
Bars of width 1, heights given. Compute total water trapped after rain.

```
[4, 2, 0, 3, 2, 5] → 9
[0,1,0,2,1,0,1,3,2,1,2,1] → 6
```

## Key formula — water on one bar

```
water[i] = min(maxLeft[i], maxRight[i]) − height[i]
```
- `maxLeft[i]` = tallest bar in `[0 .. i]`, `maxRight[i]` = tallest bar in `[i .. n-1]` (both include `i` → never negative)
- Water rises to the **shorter** of the two walls

| i | h | maxL | maxR | min | water |
|---|---|---|---|---|---|
| 0 | 4 | 4 | 5 | 4 | 0 |
| 1 | 2 | 4 | 5 | 4 | 2 |
| 2 | 0 | 4 | 5 | 4 | 4 |
| 3 | 3 | 4 | 5 | 4 | 1 |
| 4 | 2 | 4 | 5 | 4 | 2 |
| 5 | 5 | 5 | 5 | 5 | 0 |

Total = 9

## Approach 1 — Brute force, O(n²) time, O(1) space

```python
class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        res = 0
        for i in range(n):
            leftMax = rightMax = height[i]       # reset BOTH per i
            for j in range(i + 1):
                leftMax = max(leftMax, height[j])
            for j in range(i, n):
                rightMax = max(rightMax, height[j])
            res += min(leftMax, rightMax) - height[i]
        return res
```

### Bug found: not resetting `rightMax`
Declaring `leftMax = rightMax = 0` **outside** the loop breaks it.

- Left range `[0 .. i]` **grows** as `i` increases → old max still valid → carrying `leftMax` over is fine ✅
- Right range `[i .. n-1]` **shrinks** → old max may be a bar now **behind** `i` → stale, too big ❌

```
[1, 2, 3, 2, 2, 0, 1], i = 4
right range [2, 0, 1] → true rightMax = 2
buggy rightMax = 3 (from index 2, now behind i) → overcounts water
```

> **A running max works for a growing range, not a shrinking one.**

Fix: reset `rightMax` inside the loop (`= 0` works since heights ≥ 0, or `= height[i]`).

## Approach 2 — Prefix/suffix max arrays, O(n) time, O(n) space

Apply the insight: build each max in the direction where its range **grows**.
- Left → right: left range grows → `max_left`
- Right → left: right range grows → `max_right`

```python
class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        max_left = [0] * n
        max_right = [0] * n

        max_left[0] = height[0]
        for i in range(1, n):
            max_left[i] = max(max_left[i - 1], height[i])

        max_right[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            max_right[i] = max(max_right[i + 1], height[i])

        return sum(min(max_left[i], max_right[i]) - height[i] for i in range(n))
```

## Approach 3 — Two pointers, O(n) time, O(1) space

```python
class Solution:
    def trap(self, height: list[int]) -> int:
        if not height:
            return 0
        l, r = 0, len(height) - 1
        leftMax, rightMax = height[l], height[r]
        res = 0
        while l < r:
            if leftMax < rightMax:                  # left wall is the limit
                l += 1
                leftMax = max(leftMax, height[l])   # update max FIRST
                res += leftMax - height[l]          # never negative
            else:                                   # right wall is the limit
                r -= 1
                rightMax = max(rightMax, height[r])
                res += rightMax - height[r]
        return res
```

### Why it works — we only need the SMALLER max

**`leftMax < rightMax` → water level at `l` is exactly `leftMax`.**
- Left side: `leftMax` = tallest in `[0 .. l]`, known exactly.
- Right side: not fully seen, but there is **at least** a wall of `rightMax` to the right → true max right ≥ `rightMax` > `leftMax`.
- → `min(true maxL, true maxR) = leftMax`. A taller hidden bar on the right only makes the right wall taller; the level is still capped by `leftMax`.
- Amount on bar `l` = `leftMax − height[l]`.

**`leftMax >= rightMax` → water level at `r` is exactly `rightMax`** (mirror; equality can go either side).

> **Compare the two maxes → the smaller side's water level is fixed → compute that side, move inward.**

Same elimination idea as Two Sum II: each step one end gets a **certain** answer and is thrown away.

### Why `height[0]` and `height[n-1]` are skipped
End bars can **never** hold water (no wall on the outer side → water spills off).
They serve as the starting walls, and the pointers move inward **before** computing.

### Why the meeting bar (`l == r`) is never missed
> A pointer only stops when its side becomes the taller wall, and its max only rises when it steps onto a taller bar → a **waiting pointer always stands on the tallest bar of its side**.

So they meet on a tallest bar → holds 0 water → nothing lost.

### Trace `[4, 2, 0, 3, 2, 5]`

| Step | l | r | leftMax | rightMax | Move | Bar h | Water | res |
|---|---|---|---|---|---|---|---|---|
| start | 0 | 5 | 4 | 5 | | | | 0 |
| 1 | 1 | 5 | 4 | 5 | left | 2 | 2 | 2 |
| 2 | 2 | 5 | 4 | 5 | left | 0 | 4 | 6 |
| 3 | 3 | 5 | 4 | 5 | left | 3 | 1 | 7 |
| 4 | 4 | 5 | 4 | 5 | left | 2 | 2 | 9 |
| end | 5 | 5 | | | meet on the 5 | | | **9** |

### Variation — sentinel start (`l = -1`, `r = n`, maxes = 0)
Imaginary walls of height 0 outside the array.
After 2 steps it reaches the exact standard state (end bars "processed" with 0 water) → same answer.
⚠️ All-zero input: only `r` moves → reaches `-1` → `height[-1]` wraps in Python (works by luck), crashes in Java/C++.
→ Use the standard start.

## Complexity summary

| Approach | Time | Space |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Prefix/suffix arrays | O(n) | O(n) |
| Two pointers | O(n) | O(1) |

Two pointers: `r − l` shrinks by exactly 1 per iteration → n − 1 iterations, O(1) work each.

## How to arrive at it (the path, not magic)
1. Formula for **one** bar: `min(maxL, maxR) − h`
2. Brute force: recompute both maxes per bar → O(n²)
3. Repeated work → precompute with running maxes (growing direction) → O(n), O(n)
4. Only the **smaller** max matters → two pointers, decide the smaller side → O(1) space

## Traps
- ❌ Running `rightMax` left-to-right without reset (shrinking range)
- ❌ Adding water **before** updating the max → negative water when the new bar is taller
- ❌ Forgetting the empty / single-bar case (0 water)