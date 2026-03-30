class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        rList = []
        p = 1
        for i in range(0, len(nums)):
            for j in range(0, len(nums)):
                if i!=j:
                    p*=nums[j]
            rList.append(p)
            p = 1
        return rList