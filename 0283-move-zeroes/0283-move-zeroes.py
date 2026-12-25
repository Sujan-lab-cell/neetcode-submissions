class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        s=0
        f=0
        while f<len(nums):
            if nums[f]==0:
                f+=1
                continue
            if nums[s]==0:
                nums[s],nums[f]=nums[f],nums[s]
            f+=1
            s+=1
        return nums
        