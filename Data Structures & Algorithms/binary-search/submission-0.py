class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l = 0       #First index
        r = n - 1   #Last index
        while l <= r:
            mid = l + ((r - l) // 2) # Mid index
            # Target found  
            if nums[mid] == target: 
                return mid
            # Target in left side
            elif target < nums[mid]:
                r = mid - 1
            # Target in right side
            else:
                l = mid + 1
        return -1
