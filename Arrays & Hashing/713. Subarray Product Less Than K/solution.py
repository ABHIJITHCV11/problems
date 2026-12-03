class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        l = 0
        cnt = 0
        pre_fix = 1
        
        for r in range(len(nums)):
            pre_fix = pre_fix * nums[r]

            while pre_fix >= k and l <= r: # pre_fix is invalid make it valid again | its abusrd if l > r | because idk what that is intution says its notright !
                pre_fix = pre_fix / nums[l]
                l+=1 # now pre_fix will be valid again


            cnt = cnt + (r-l+1) # if we increase on element to an existing sub array it can create len(subarray) number of new eleemts
            print(cnt)

        return cnt