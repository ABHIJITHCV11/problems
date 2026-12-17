# Solution 5 — Dict with last index (jump) ⭐
# Time: O(n) | Space: O(min(n, m))


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}          # char -> last index seen
        l = max_len = 0
        for r in range(len(s)):
            if s[r] in last and last[s[r]] >= l:   # duplicate is inside the current window
                l = last[s[r]] + 1                 # jump straight to dup + 1
            last[s[r]] = r
            max_len = max(max_len, r - l + 1)
        return max_len
