class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)

        for s in strs:
            letter_frequency = [0] * 26 # Every letter set to 0 frequency

            for char in s:
                letter_frequency[ord(char) - ord("a")] += 1 # Mapping the character with its ascii value and adding +1 frequency

            result[tuple(letter_frequency)].append(s)   #Appending values with the same letter_frequency list

        return result.values()  