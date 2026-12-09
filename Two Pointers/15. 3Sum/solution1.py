class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        
        ans_index = []
        ans = []

        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                for k in range(j+1,len(nums)):

                    if nums[i] + nums[j] + nums[k] == 0:
                        ans_index.append([i,j,k])
                        ans.append([nums[i], nums[j], nums[k]])

        
        for l in ans:
            l.sort()

        print(ans)

        s1 = set()
        set_ans = []

        for l in ans:
            if tuple(l) not in s1:
                set_ans.append(l)
                s1.add(tuple(l))

        return set_ans                