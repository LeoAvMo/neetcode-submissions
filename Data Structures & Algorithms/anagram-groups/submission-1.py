class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def create_frequency_list(word):
            frequencies = [0] * 26  # 26 zeros list
            for char in word:
                frequencies[ord(char) - ord("a")] += 1
            return frequencies
    
        result = defaultdict(list)

        for word in strs:
            character_frequency = create_frequency_list(word)
            # Put it in a tuple() so it can be hashable
            result[tuple(character_frequency)].append(word)   # Appending words with the same dictionaries (key)

        return result.values()  