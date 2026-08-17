class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers_set = set()
        numbers_set.update(nums)
        lists = []
        counter = 0

        if not nums:
            return 0
            
        for num in nums:
            if num - 1 in numbers_set:
                continue
            else:
                counter = num
                adding = []
                while counter in numbers_set:
                    adding.append(counter)
                    counter += 1
                lists.append(adding)
        
        lengths = []
        for l in lists:
            lengths.append(len(l))
        
        return max(lengths)
        