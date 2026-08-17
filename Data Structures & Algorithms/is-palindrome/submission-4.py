class Solution:
    def isPalindrome(self, s: str) -> bool:
        letters = {'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','0','1','2','3','4','5','6','7','8','9'}
        if not s:
            return True
        s = s.lower()
        formatted_s = ""
        for c in s:
            if c not in letters:
                continue
            else:
                formatted_s += c
        s = formatted_s
        n = len(s)
        mid = n // 2
        
        for i in range(mid):
            left = i
            right = n - i - 1
            if s[left] == s[right]:
                continue
            else:
                return False
        return True