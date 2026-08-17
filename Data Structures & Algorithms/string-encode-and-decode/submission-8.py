class Solution:

    def encode(self, strs: List[str]) -> str:
        result_string = ""
        letters_per_word = []
        # Count each word's length
        for s in strs:
            letters_per_word.append(len(s))
        # Add separator: (letters_per_word)#(word)
        for i in range(len(strs)):
            result_string += str(letters_per_word[i]) + "#" + str(strs[i])
        return result_string

    def decode(self, s: str) -> List[str]:
            # Initial parameters
        word = ""
        result_list = []
        i = 0
        
        # Empty array case
        if s == word:
            return result_list
        
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])    #Get character before the "#", the length of the word
            result_list.append(s[j + 1 : j + 1 + length])   
            i = j + 1 + length
        return result_list