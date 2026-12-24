class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums=sorted(nums)
        output=[]
        for i in range(len(nums)):
            if i>0 and nums[i]==nums[i-1]:
                continue
            target=-nums[i]
            k=i+1
            j=len(nums)-1
            while j>k:
                summ=nums[k]+nums[j]
                if summ==target:
                    output.append([nums[i],nums[k],nums[j]])
                    k+=1
                    j-=1
                    while j>k and nums[k]==nums[k-1]:
                        k+=1
                elif summ>target:
                    j-=1
                else:
                    k+=1
        return output

