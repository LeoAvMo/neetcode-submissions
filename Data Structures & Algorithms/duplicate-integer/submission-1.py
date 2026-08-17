class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool: 
        appears = {}
        for num in nums:
            if str(num) in appears:
                return True
            else:
                appears[str(num)] = True
        return False