class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencies = {}
        for num in nums:
            if num not in frequencies:
                frequencies[num] = 1
            else:
                frequencies[num] += 1

        
        n = len(nums)        
        bucket_list = [[] for _ in range(n + 1)] 

        # Iterating keys
        for num in frequencies:
            freq = frequencies[num]
            bucket_list[freq].append(int(num))

        top_k = []
        
        for values in reversed(bucket_list):
            for val in values:
                top_k.append(val)
                k -= 1
                if k == 0:
                    return top_k
        return top_k