class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        t=""
        for i in s:
            if i.isalpha() or i.isdigit():
                t+=i
        s=t
        i=0
        j=len(s)-1
        while j>i:
            if s[i]!=s[j]:
                return False
            i+=1
            j-=1
        return True