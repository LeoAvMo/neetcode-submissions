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
                while i in numbers_set: #Adding to sequence while right neighbour exists
                    sequence.append(i)
                    i += 1
                # Adding to sequences
                sequences.append(sequence)
        
        # Get length of each sequences found in the array
        lengths = []
        for seq in sequences:
            lengths.append(len(seq))
        
        # Return the max sequence
        return max(lengths)
        