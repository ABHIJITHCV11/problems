class Solution:
    # THIS IS WRONG
    def firstMissingPositive(self, nums: list[int]) -> int:
    
        for i in range(len(nums)):
            if nums[i] < 0:
                nums[i] = -1 * nums[i]

        print('before',(nums))

        for num in nums:
            if abs(num) <= len(nums):
                print(num)
                if nums[abs(num)-1] > 0 and num != 0:
                    nums[abs(num)-1] = - nums[abs(num)-1]

            print('in',(nums))

        print('after',nums)

        for i in range(len(nums)):
            if nums[i] >= 0:
                return i+1

        return len(nums) + 1



        # [4,2,13,5,1,0]