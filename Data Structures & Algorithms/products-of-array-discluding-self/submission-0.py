class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output=[1]
        for i in range(len(nums)):
            if i==0:
                pro=nums[i]
            else:
                output.append(pro)
                pro*=nums[i]
        for i in range(len(nums)-1,-1,-1):
            if i==len(nums)-1:
                pro1=nums[i]
            else:
                output[i]*=pro1
                pro1*=nums[i]
        return output        



