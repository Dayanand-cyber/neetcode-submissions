class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for i in strs:
            res=res+str(len(i))+"#"+i
        return res
    def decode(self, s: str) -> List[str]:
        l=[]
        i=0
        while len(s)>i:
            j=i
            while s[j]!="#":
                j+=1
            length=int(s[i:j])
            l.append(s[j+1:j+1+length])
            i=j+1+length
        return l
                

