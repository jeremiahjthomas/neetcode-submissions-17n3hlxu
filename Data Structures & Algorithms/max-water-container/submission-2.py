class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        area = 0
        while(l < r):
            currArea = min(heights[l], heights[r]) * (r - l)
            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
            area = max(currArea, area)
        return area


         