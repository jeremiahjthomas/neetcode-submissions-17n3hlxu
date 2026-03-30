class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #O(n^2)
        # for i in range(0,len(nums)):
        #     for j in range(0,len(nums)):
        #         if nums[i] + nums[j] == target and i!=j:
        #             s = [i,j]
        #             return s
        # return []
        s = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in s:
                return [s[diff], i]
            s[n] = i
        return
        

        

                 
        