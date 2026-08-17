class Solution:
    def trap(self, height: List[int]) -> int:

        if not height:
            return 0

        l = 0
        r = len(height) - 1
        total_water = 0
        maxL = height[l]
        maxR = height[r]

        while l < r:
            if maxL <= maxR:
                l += 1
                if height[l] > maxL:
                    maxL = height[l]
                total_water += maxL - height[l]

            else: 
                r -= 1
                if height[r] > maxR:
                    maxR = height[r]
                total_water += maxR - height[r]

        return total_water