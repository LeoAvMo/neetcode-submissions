class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref_array = []
        post_array = []
        output = []
        i = 1

        # Adding prefixes
        for num in nums:
            i *= num
            pref_array.append(i)
        
        # Adding postfixes
        i = 1
        nums.reverse()
        for num in nums:
            i *= num
            post_array.append(i)
        
        # Reversing to normal
        post_array.reverse()
        nums.reverse()

        # Adding values to output
        n = len(nums)
        for i in range(n):
            if i == 0:
                output.append(post_array[i + 1])
            elif i == n - 1:
                output.append(pref_array[i - 1])
            else:
                output.append(pref_array[i - 1] * post_array[i + 1])
        
        return output