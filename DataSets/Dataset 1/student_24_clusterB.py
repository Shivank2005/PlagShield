
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        end = len(height) - 1
        res = 0
        while left < end:
            w = end - left
            h = min(height[left], height[end])
            res = max(res, w * h)
            if height[left] < height[end]:
                left += 1
            else:
                end -= 1
        return res
