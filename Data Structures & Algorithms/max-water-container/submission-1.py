class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights)-1
        res = 0

        while left<right:
            w = right-left
            h = min(heights[left],heights[right])
            res = max(res, w*h)
            if heights[left]>=heights[right]:
                right-=1
            else:
                left+=1
        return res