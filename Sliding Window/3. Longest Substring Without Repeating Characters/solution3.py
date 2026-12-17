# Solution 3 — Set, delete from l (`while` version) — the main template ⭐
# Time: O(n) amortized | Space: O(min(n, m))


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        l = 0
        max_len = 0

        for r in range(len(s)):
            while s[r] in window:      # duplicate: shrink from the left until it's gone
                window.remove(s[l])
                l += 1
            window.add(s[r])           # window is valid now
            max_len = max(max_len, r - l + 1)

        return max_len
