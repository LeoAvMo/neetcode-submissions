class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Add numbers to set
        numbers_set = set()
        numbers_set.update(nums)
        sequences = []
        i = 0

        # Input is empty
        if not nums:
            return 0

        for num in nums:
            # There is a left neighbor, don't add to list of sequence starters
            if num - 1 in numbers_set:
                continue
            else:   #It is a sequence starter
                i = num
                sequence = []
                while i in numbers_set:
                    sequence.append(i)
                    i += 1
                sequences.append(sequence)
        
        lengths = []
        for seq in sequences:
            lengths.append(len(seq))
        
        return max(lengths)
        