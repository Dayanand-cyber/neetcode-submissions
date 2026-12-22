class Solution:
    def isPalindrome(self, s: str) -> bool:
        i=0
        j=len(s)-1
        while j>=i:
            while j>i and not self.alpnum(s[i]):
                i+=1
            while j>i and not self.alpnum(s[j]):
                j-=1
            if s[i].lower()!=s[j].lower():
                return False
            i+=1
            j-=1
        return True
    def alpnum(self,c):
        return (ord("Z")>=ord(c)>=(ord("A")) or 
        (ord("9")>=ord(c)>=ord("0"))
        or (ord("z") >=ord(c) >=ord("a")))