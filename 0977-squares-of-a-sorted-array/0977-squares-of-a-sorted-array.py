class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l = 0
        r = len(nums) - 1

        result = [0] * len(nums)
        pos = len(nums) - 1

        while l <= r:
            left_square = nums[l] ** 2
            right_square = nums[r] ** 2

            if left_square > right_square:
                result[pos] = left_square
                l += 1
            else:
                result[pos] = right_square
                r -= 1

            pos -= 1

        return result