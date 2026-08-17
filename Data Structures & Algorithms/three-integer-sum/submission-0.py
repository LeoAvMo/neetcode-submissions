class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        n = len(nums)

        for i, a in enumerate(nums):
            
            # If it's not in the first poistion and not repeating the index
            if i > 0 and nums[i - 1] == a:
                continue
            
            j = i + 1       # left
            k = n - 1   # right

            while j < k:
                threeSum = a + nums[j] + nums[k]
                if threeSum > 0:
                    k -= 1
                elif threeSum < 0:
                    j += 1
                else:
                    result.append([a,nums[j],nums[k]])
                    j += 1
                    while nums[j] == nums[j - 1] and j < k:
                        j += 1
                        
        return result

