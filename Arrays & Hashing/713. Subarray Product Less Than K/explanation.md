# 713. Subarray Product Less Than K (Medium) — Sliding Window

## Idea in one line
Grow the window to the right. If the product gets too big (>= k), shrink from the left
until it's valid again. Then count every valid subarray that ENDS at r.

## Why sliding window works here
All numbers are positive (>= 1), so:
- Adding a number on the right  -> product goes UP (or stays the same)
- Removing a number on the left -> product goes DOWN (or stays the same)

That means:
1. If a window is valid, every smaller piece of it (same right end) is also valid.
2. If a window is too big, adding more on the right keeps it too big.
   -> A start index we drop is NEVER valid again, so l only moves forward.

## ⭐ The counting trick (the key part)
When window [l .. r] is valid, ALL subarrays ending at r that start inside the window are valid:

    [l..r], [l+1..r], ..., [r..r]   -> that's (r - l + 1) subarrays

Look only at the start of each subarray. The end is always r, so the only thing that changes is where it starts:

[l   .. r]   starts at l
[l+1 .. r]   starts at l+1
[l+2 .. r]   starts at l+2
...
[r   .. r]   starts at r

So the question becomes: how many numbers are there from l to r, including both ends?

With real numbers: l = 1, r = 3, window [5, 2, 6]

start = 1  ->  [5, 2, 6]
start = 2  ->  [2, 6]
start = 3  ->  [6]

The starts are 1, 2, 3, which is 3 subarrays. Now r − l = 3 − 1 = 2. That's one short.

Why the +1: it's the same gap-vs-count idea you've seen before.

index:   1     2     3
         ●-----●-----●
           gap   gap
r − l counts the gaps between the start positions (2).
But you're counting the positions themselves (3).
There's always one more position than gaps, hence r − l + 1.

Check with the edges:

l = r = 2: just [nums[2]], which is 1 subarray. 2 − 2 + 1 = 1 ✓
Empty window, l = r + 1: 0 subarrays. r − (r+1) + 1 = 0 ✓

Shortcut: r − l + 1 is also just the length of the window. "The number of valid subarrays ending at r" = "how many elements are in the window." Each element in the window can be a starting point.


So at each step:   count += r - l + 1

Each subarray is counted exactly once — at its right end r. No misses, no double counts.

## Trace: nums = [10, 5, 2, 6], k = 100
| r | product      | l | window   | new (r-l+1) | total |
|---|--------------|---|----------|-------------|-------|
| 0 | 10           | 0 | [10]     | 1           | 1     |
| 1 | 50           | 0 | [10,5]   | 2           | 3     |
| 2 | 100 -> /10=10| 1 | [5,2]    | 2           | 5     |
| 3 | 60           | 1 | [5,2,6]  | 3           | 8 ✓   |

## Code
    def numSubarrayProductLessThanK(self, nums, k):
        l = 0
        cnt = 0
        prod = 1
        for r in range(len(nums)):
            prod *= nums[r]
            while prod >= k and l <= r:   # shrink until valid (l can reach r+1 = empty window)
                prod //= nums[l]          # use // not / (avoid floats)
                l += 1
            cnt += r - l + 1              # all valid subarrays ending at r
        return cnt

## Edge case
k <= 1 -> nothing can be < k (products of positive ints are >= 1).
The `l <= r` guard handles it: window becomes empty (l = r+1), adds 0.

## Complexity
- Time: O(n) — r moves n times, l moves at most n times TOTAL (never goes back) -> 2n steps.
- Space: O(1)

## Sliding window vs prefix sum + hashmap
- Sliding window: needs a MONOTONIC condition (all positive numbers, sum/product, < or <=).
- Prefix + hashmap (LC 560): needed when there are negatives or an EXACT target (== k).

## Mistakes I made
- Used `/` instead of `//` (float division)
- Left a debug print inside the loop (repeat!)