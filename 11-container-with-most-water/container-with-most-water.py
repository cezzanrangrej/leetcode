class Solution:
    def maxArea(self, height: list[int]) -> int:
        n=len(height)-1
        left=0
        right=n
        mx=0

        while left<right:
            if height[left]>height[right]:
                area=height[right]*n

                right-=1
                n-=1
            else:
                area=height[left]*n

                left+=1
                n-=1
            mx=max(mx,area)
        return mx

            