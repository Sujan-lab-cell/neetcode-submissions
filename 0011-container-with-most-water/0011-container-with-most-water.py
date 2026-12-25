class Solution:
    def maxArea(self, height: list[int]) -> int:
        l=0
        r=len(height)-1
        vol=0
        while l<r:
            wid=r-l
            best_high=min(height[l],height[r])*wid
            vol=max(vol,best_high)
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return vol

        