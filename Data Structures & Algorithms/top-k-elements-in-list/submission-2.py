class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap={}
        for i in nums:
            if i not in hashmap:
                hashmap[i]=1
            else:
                hashmap[i]+=1
        j=0
        answer=[]
        while(k>j):
            top_key=max(hashmap,key=hashmap.get)
            answer.append(top_key)
            j+=1
            del hashmap[top_key]
        return answer
