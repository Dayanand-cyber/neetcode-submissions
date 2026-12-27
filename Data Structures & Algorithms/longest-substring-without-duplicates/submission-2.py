class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hashset=set()
        r=0
        l=0
        best_count=0
        while len(s)>r:
            while s[r] in hashset:
                hashset.remove(s[l])
                l+=1
            best_count=max(best_count,r-l+1)
            hashset.add(s[r])
            r+=1
        return best_count

