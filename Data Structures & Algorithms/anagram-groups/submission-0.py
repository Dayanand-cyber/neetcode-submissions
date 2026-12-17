class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap={}


        for i in strs:
            l=[0]*26
            for j in i:
                l[ord(j)-ord('a')]+=1
            l=tuple(l)
            if l not in hashmap:
                hashmap[l]=[i]
            else:
                hashmap[l].append(i)
        
        answer=[]
        for key,value in hashmap.items():
            answer.append(hashmap[key])
        return answer