class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l=0
        r=len(nums)-1
        result=[0]*len(nums)
        pos=len(nums)-1
        while l<=r:
            left=nums[l]**2
            right=nums[r]**2
            if left>right:
                result[pos]=left
                l+=1
            else:
                result[pos]=right
                r-=1
            pos-=1
        return result