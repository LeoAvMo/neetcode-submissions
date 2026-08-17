class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        matchingClosures = {
            ")" : "(",
            "}" : "{",
            "]" : "[" 
        }

        for char in s:
            if char in matchingClosures:
                if stack and stack[-1] == matchingClosures[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
                
        if not stack:
            return True
        else:
            return False