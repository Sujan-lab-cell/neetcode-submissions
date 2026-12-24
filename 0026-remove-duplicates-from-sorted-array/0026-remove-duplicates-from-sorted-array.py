class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        l=0
        r=l+1
        k=1
        if nums is None:
            return []
        while r<=len(nums)-1:
            if nums[l]==nums[r]:
                r+=1
                continue
            else:
                l+=1
                nums[l]=nums[r]
                k+=1
                r+=1
        return k
            
        