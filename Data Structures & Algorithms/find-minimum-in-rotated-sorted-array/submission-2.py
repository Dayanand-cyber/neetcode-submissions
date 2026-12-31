class Solution:
    def findMin(self, nums: List[int]) -> int:
        res=nums[0]
        l=0
        r=len(nums)-1
        while r>=l:
            if nums[r]>nums[l]:
                res=min(res,nums[l])
                break
            m=l+(r-l)//2
            res=min(res,nums[m])
            if nums[l]>nums[m]:
                r=m-1
            else:
                l=m+1
        return res