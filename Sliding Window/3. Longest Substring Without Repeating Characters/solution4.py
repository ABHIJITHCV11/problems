# Solution 4 — Set, delete from l (`if` version, my Aug 2026 solution)
# Same algorithm as Solution 3: r waits while l catches up.
# Time: O(n) amortized | Space: O(min(n, m))


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r, max_len = 0, 0, 0
        window = set()

        while r < len(s):
            if s[r] in window:
                window.remove(s[l])    # shrink one step, r stays put
                l += 1
            else:
                window.add(s[r])
                max_len = max(max_len, r - l + 1)
                r += 1

        return max_len
