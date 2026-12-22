 # optimized\n
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left_ptr = 0
        right = len(height) - 1
        res = 0
        while left_ptr < right:
            width = right - left_ptr
            h = min(height[left_ptr], height[right])
            res = max(res, width * h)
            if height[left_ptr] < height[right]:
                left_ptr += 1
            else:
                right -= 1
        return res
