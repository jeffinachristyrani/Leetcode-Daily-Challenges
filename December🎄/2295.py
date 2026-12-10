class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos={}
        for i in range(len(nums)):
            n=nums[i]
            pos[n]=i
        for old, new in operations:
            ind=pos[old]           
            nums[ind]=new 
            pos[new]=ind
        return nums
