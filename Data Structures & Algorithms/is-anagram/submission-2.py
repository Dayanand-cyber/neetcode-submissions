class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        setS={}
        setT={}
        if len(s)!=len(t):
            return False
        n=len(s)
        for i in range(n):
            if s[i] not in setS:
                setS[s[i]]=s.count(s[i])
        for i in range(n):
            if t[i] not in setT:
                setT[t[i]]=t.count(t[i])
        for key,item in setS.items():
            if setT.get(key,0)!=item:
                return False
        return True        

