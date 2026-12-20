# LC 424 — Longest Repeating Character Replacement (Medium)

**Category:** Sliding Window (variable size, maximize)

Given a string `s` of uppercase letters and an integer `k`, you can change **at most k** characters to any other uppercase letter. Return the length of the longest substring that can be made of **one repeated letter**.

```
s = "ABAB",    k = 2  →  4   (change both A's to B, or both B's to A)
s = "AABABBA", k = 1  →  4   ("AABA" → change the B → "AAAA")
```

---

## The validity check (used by every solution)

For a window, keep the **most common letter** and change everything else.

```
changes needed = window size − count of most common letter
window is valid  ⟺  (r − l + 1) − max_frq ≤ k
```

Example: `"AABA"`, k = 1 → keep A (3), change the B → 4 − 3 = 1 ≤ 1 ✓

---

## Solution 1 — Brute force (my solution)

**Idea:** try every start `i`, extend `j`, stop at the first invalid window.

```python
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_res = 0

        for i in range(len(s)):
            frq = {}
            cur_max = s[i]

            for j in range(i, len(s)):
                if s[j] not in frq:
                    frq[s[j]] = 0
                frq[s[j]] += 1

                if frq[s[j]] >= frq[cur_max]:
                    cur_max = s[j]

                if (j - i + 1) - frq[cur_max] <= k:
                    max_res = max(max_res, j - i + 1)
                else:
                    break

        return max_res
```

**Why the `break` is safe:** once a window starting at `i` is invalid, making it longer can't fix it. Size grows by 1, max count grows by **at most** 1 → changes needed never goes down.

**Time: O(n²)**
- Outer loop: n starts. Inner loop: up to n steps, each O(1).
- Unlike LC 3, the inner loop isn't capped at m — `"AAAA...A"` can be as long as the whole string.

**Space: O(1)** — dict holds at most 26 letters.

**The waste:** when `i..j` breaks, everything is thrown away — restart from `i + 1`, rebuild `frq`, walk `j` again over chars already seen.

---

## Solution 2 — Sliding window, recompute the real max (safe fallback)

**Idea:** don't restart `j`. Keep `r` moving; when invalid, move `l` forward. Recompute the **real** max over the 26 counts every check.

```python
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        frq = {}
        l = 0
        res = 0

        for r in range(len(s)):
            frq[s[r]] = frq.get(s[r], 0) + 1

            while (r - l + 1) - max(frq.values()) > k:
                frq[s[l]] -= 1
                l += 1

            res = max(res, r - l + 1)

        return res
```

**Time: O(26 · n) = O(n)**
- `l` and `r` each move at most n times → ≤ 2n steps (amortized, same as LC 3).
- Each step calls `max(frq.values())` → up to 26 work.

**Space: O(1)** (26 letters)

**Use this in an interview if you forget the stale-max trick.** It's fully correct and still O(n).

### 2b — Try each letter as the "keep" letter (my earlier working version)

For each letter `c`: longest window with at most k letters that aren't `c`.

```python
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        for c in set(s):
            l = 0
            others = 0                  # letters in window that are not c
            for r in range(len(s)):
                if s[r] != c:
                    others += 1
                while others > k:
                    if s[l] != c:
                        others -= 1
                    l += 1
                res = max(res, r - l + 1)
        return res
```

**Time: O(26 · n)** — one O(n) sliding pass per letter, at most 26 letters. **Space: O(1).**

Same shape as LC 1004 (Max Consecutive Ones III).

---

## Solution 3 — Optimal: stale `max_frq` ⭐

```python
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, res = 0, 0
        frq = {}
        max_frq = 0

        for r in range(len(s)):
            if s[r] not in frq:
                frq[s[r]] = 0
            frq[s[r]] += 1

            max_frq = max(frq[s[r]], max_frq)   # only ever goes up

            while (r - l + 1) - max_frq > k: # this while can be if loop also
                frq[s[l]] -= 1                  # max_frq NOT updated here
                l += 1

            res = max(res, r - l + 1)

        return res
```

**Time: O(n)** — each step is O(1). No 26-loop.
**Space: O(1)** (26 letters)

### Why we don't update `max_frq` when shrinking

Yes — when `frq[s[l]]` goes down, the **real** max can go down too. `max_frq` becomes stale (too big). That's on purpose.

**Fact 1 — the window never gets smaller.**
- Before adding `s[r]`: window was fine, `size − max_frq ≤ k`.
- Add one letter: size +1, max_frq same or +1 → over the limit by **at most 1**.
- Remove one letter from the left (max_frq unchanged) → back within the limit.
- So the `while` runs **at most once** per step:

| What happens | Size |
|---|---|
| No removal | grows by 1 |
| One removal | stays the same (slides right) |

→ The window's **size** is always the best answer so far. The window isn't the answer — its size is.

**Fact 2 — the window only grows when `max_frq` hits a new high.**
- Biggest possible valid window = `max_frq + k`.
- To beat `res`, you need a **bigger** `max_frq` than ever before.
- `max_frq` only goes up through `frq[s[r]]` — the count of the letter just added — which is always **real**.
- So a real chance to grow is never missed.

**One line:** `max_frq` only matters when it goes up, because only a bigger `max_frq` can give a bigger answer.

### Trace: `s = "AAABCDAAAA"`, `k = 1`

| r | char | max_frq | window | size | res |
|---|---|---|---|---|---|
| 0 | A | 1 | A | 1 | 1 |
| 1 | A | 2 | AA | 2 | 2 |
| 2 | A | 3 | AAA | 3 | 3 |
| 3 | B | 3 | AAAB | 4 | 4 |
| 4 | C | 3 | AABC ✗ | 4 | 4 |
| 5 | D | 3 | ABCD ✗ | 4 | 4 |
| 6 | A | 3 | BCDA ✗ | 4 | 4 |
| 7 | A | 3 | CDAA ✗ | 4 | 4 |
| 8 | A | 3 | DAAA | 4 | 4 |
| 9 | A | **4** (new high) | DAAAA | **5** | **5** |

- **Rows 4–7:** window is really invalid (✗), but it just slides at size 4. `res` stays 4. Nothing breaks.
- **Row 9:** A's real count hits 4 → new high → window grows to 5.
- **Size column always equals res column.**

Stale `max_frq` can make the window slide when it "should" shrink — but it never makes it grow when it shouldn't.

---

## All solutions side by side

| # | Approach | Time | Space | Note |
|---|---|---|---|---|
| 1 | Brute force | O(n²) | O(1) | Restarts `j` for every `i` |
| 2 | Slide + recompute real max | O(26n) = O(n) | O(1) | Safe interview fallback |
| 2b | Try each letter as "keep" | O(26n) = O(n) | O(1) | Same shape as LC 1004 |
| 3 | Slide + stale `max_frq` | **O(n)** | O(1) | The trick — window never shrinks |

---

## Edge cases to test

| Input | k | Expected | Why |
|---|---|---|---|
| `"A"` | 0 | 1 | Single char |
| `"AAAA"` | 0 | 4 | Already all same |
| `"ABCD"` | 0 | 1 | No changes allowed |
| `"ABAB"` | 2 | 4 | k covers the whole string |
| `"AABABBA"` | 1 | 4 | Standard example |
| `"AAABCDAAAA"` | 1 | 5 | Stale max trace above |

## Common mistakes

- Thinking `max_frq` must be decreased on shrink — it doesn't (see Fact 1 + Fact 2).
- Updating `res` **before** the shrink → can record an invalid bigger window.
- Using `r − l` instead of `r − l + 1` for size.

---

## My learnings

- **Brute force first, done myself.** Got the validity condition and the safe `break` on my own.
- **This one was hard:** spent 4+ hours on the optimal version before looking at the solution. That's normal — the stale `max_frq` is one of the least intuitive tricks in Sliding Window.
- **The question that mattered:** "if `frq[s[l]]` goes down, can `max_frq` go down too?" — yes, and the answer is that it doesn't matter.
- **What made it click:** "rows 4–7: the window is really invalid, but it just slides at size 4 and res stays 4. Nothing breaks." Tracing by hand > reading the proof.
- **The window never shrinks** — so its size is the best answer so far, and it only grows on a real new high.
- **Reusable idea — the non-shrinking window:** when you only want the *longest* window, never shrink below your best; slide, and grow when you can. Shows up in LC 1004, LC 2024, LC 1838.
- **Broader habit — only track what can improve the answer:** Best Time to Buy (only the lowest price matters), LC 424 (only a new high `max_frq` matters). Comes back in DP and greedy.
- **Interview safety net:** if the stale trick won't come, write Solution 2 (recompute real max) — still O(n).

## Pattern link

```python
for r in range(len(s)):
    add s[r]
    while window is invalid:
        remove s[l]; l += 1
    update answer with r - l + 1
```

Same skeleton → LC 3 (Longest Substring Without Repeating), LC 76 (Minimum Window Substring, minimize version).
