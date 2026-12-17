# Solution 2 — Set with rebuild (slow, for understanding only)
# Time: O(n · m) | Space: O(min(n, m))


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        l = 0
        max_len = 0

        for r in range(len(s)):
            if s[r] in window:
                # 1. find where the old copy of s[r] is
                dup = l
                while s[dup] != s[r]:
                    dup += 1

                # 2. new window starts right after it
                l = dup + 1

                # 3. throw away the set and rebuild it from l to r
                window = set()
                for i in range(l, r + 1):
                    window.add(s[i])
            else:
                window.add(s[r])

            max_len = max(max_len, r - l + 1)

        return max_len
