class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1)>len(s2):
            return False

        s1_hashmap={}
        for i in range(26):
            s=chr(ord('a')+i)
            s1_hashmap[s]=0
        for i in s1:
            s1_hashmap[i]+=1
        
        s2_hashmap={}
        for i in range(26):
            s=chr(ord('a')+i)
            s2_hashmap[s]=0

        for i in range(len(s1)):
            s2_hashmap[s2[i]]+=1
        
        l=0
        r=len(s1)-1
        while len(s2)>r:
            if s1_hashmap == s2_hashmap:
                return True
            
            s2_hashmap[s2[l]] -= 1
            l += 1
            r += 1
            if r < len(s2):
                s2_hashmap[s2[r]] += 1
        return False
                
        


