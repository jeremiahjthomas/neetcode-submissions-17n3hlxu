class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        rList = []
        freq = {}
        for i in range(0, len(nums)):
            if nums[i] not in freq:
                freq[nums[i]] = 0 #why set to 0 not 1?
            if nums[i] in freq:
                freq[nums[i]] += 1
        for i in range(0,k):
            currMax = 0
            maxNum = 0
            for num in freq:
                if freq[num] > currMax:
                    currMax = freq[num]
                    maxNum = num
            rList.append(maxNum)
            freq[maxNum] = 0
        return rList
            

        
        

