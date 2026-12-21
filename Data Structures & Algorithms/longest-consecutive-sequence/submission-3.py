class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset=set(nums)
        best_count=0
        for i in hashset:
            if i-1 not in hashset:
                count=0
                while (i+count) in hashset:
                    count+=1
                best_count=max(best_count,count)
        return best_count
