class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        x = set()
        for n in nums:
            if n in x and len(x) != 0:
                return True
            x.add(n)
        return False
        
