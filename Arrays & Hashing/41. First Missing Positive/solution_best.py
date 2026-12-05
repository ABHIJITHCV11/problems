class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums)

        # 1. useless values (<= 0) -> n+1 (out of range, ignored)
        for i in range(n):
            if nums[i] <= 0:
                nums[i] = n + 1

        # 2. mark value v as present: make nums[v-1] negative
        for num in nums:
            v = abs(num)
            if v <= n and nums[v - 1] > 0:
                nums[v - 1] = -nums[v - 1]

        # 3. first slot still positive -> that number is missing
        for i in range(n):
            if nums[i] > 0:
                return i + 1

        return n + 1