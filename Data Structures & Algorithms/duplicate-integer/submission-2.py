class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = []
        seen = set(seen)
        for num in nums:
            if num not in seen:
                seen.add(num)
                continue
            if num in seen:
                return True
        return False