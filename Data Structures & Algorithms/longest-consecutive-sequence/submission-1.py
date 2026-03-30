class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        snums = set(nums)
        ml = 0
        for i in range(len(nums)):
            if nums[i] - 1 not in snums:
                done = False
                l = 1
                while(not done):
                    if nums[i] + l in snums:
                        l += 1
                    else:
                        done = True
                if l > ml:
                    ml = l 
        return ml
    


        
            

        
       
                


            

        