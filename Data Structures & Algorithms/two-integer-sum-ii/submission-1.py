class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(numbers) - 1
        i = 0
        while n > i:
            left = numbers[i]
            right = numbers[n]
            if left + right == target:
                return [i+1, n+1]
            elif left + right > target:
                n -= 1
            else:
                i += 1
        return False