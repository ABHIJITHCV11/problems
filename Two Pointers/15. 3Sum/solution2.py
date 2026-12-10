class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        n = len(nums)

        for i in range(n - 2):
            if nums[i] > 0:                          # smallest > 0 → no zero sum possible
                break
            if i > 0 and nums[i] == nums[i - 1]:     # skip duplicate first value
                continue

            l, r = i + 1, n - 1                      # Two Sum II, target = -nums[i]
            while l < r:
                s = nums[i] + nums[l] + nums[r]
                if s < 0:
                    l += 1
                elif s > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:   # skip duplicate l
                        l += 1
        return res