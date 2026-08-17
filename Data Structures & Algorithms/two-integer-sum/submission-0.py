class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        indices_dict = {}    
        for i in range(len(nums)):
            indices_dict[str(nums[i])] = i 
        
        
        for i in range(len(nums)):
            difference = target - nums[i]
            if str(difference) in indices_dict and indices_dict[str(difference)] != i:
                return [i, indices_dict[str(difference)]]
        return []