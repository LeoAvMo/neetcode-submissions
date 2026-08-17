class Solution:
    def maxArea(self, heights: List[int]) -> int:
        width = len(heights) - 1
        l = 0
        r = len(heights) - 1
        max_water = 0
        while l < r:
            
            if heights[l] <= heights[r]:
                if max_water < heights[l] * width:
                    max_water = heights[l] * width
                l += 1
            else:
                if max_water < heights[r] * width:
                    max_water = heights[r] * width
                r -= 1
            
            width -= 1
        
        return max_water