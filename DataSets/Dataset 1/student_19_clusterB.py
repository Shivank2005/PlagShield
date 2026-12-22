 # fast path\n
class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        end = len(height) - 1
        maxArea = 0
        while l < end:
            dist = end - l
            curr_h = min(height[l], height[end])
            maxArea = max(maxArea, dist * curr_h)
            if height[l] < height[end]:
                l += 1
            else:
                end -= 1
        return maxArea
